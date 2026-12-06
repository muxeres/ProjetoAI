from typing import TypedDict

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from src.registro_prompts import registro


class EstadoSupervision(TypedDict):
    huella_propuesta: str
    aprobado: bool


def nodo_supervision_humana(state: EstadoSupervision) -> dict:
    decision = interrupt(
        {
            "motivo": "aprobar nueva version de prompt en produccion",
            "huella_propuesta": state["huella_propuesta"],
        }
    )
    return {"aprobado": bool(decision)}


def nodo_aplicar_version(state: EstadoSupervision) -> dict:
    huella = state["huella_propuesta"]
    if state.get("aprobado"):
        print(f"version {huella} activada")
    else:
        print(f"version {huella} rechazada, se mantiene la anterior")
    return {}


def construir_grafo_supervision():
    builder = StateGraph(EstadoSupervision)
    builder.add_node("supervision_humana", nodo_supervision_humana)
    builder.add_node("aplicar", nodo_aplicar_version)
    builder.add_edge(START, "supervision_humana")
    builder.add_edge("supervision_humana", "aplicar")
    builder.add_edge("aplicar", END)
    return builder.compile(checkpointer=MemorySaver())


app_supervision = construir_grafo_supervision()


if __name__ == "__main__":
    candidata = registro.ultima("soporte_tienda")["huella"]

    print("=" * 48)
    print("PASO 2: punto de supervision antes de activar la version nueva")
    print("=" * 48)

    config = {"configurable": {"thread_id": "supervision-json-01"}}
    app_supervision.invoke(
        {"huella_propuesta": candidata, "aprobado": False}, config=config
    )
    snapshot = app_supervision.get_state(config)
    print("pendiente:", snapshot.interrupts[0].value)

    app_supervision.invoke(Command(resume=True), config=config)