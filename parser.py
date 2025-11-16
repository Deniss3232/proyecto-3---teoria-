"""parser.py
Módulo encargado de leer archivos YAML y construir una MT de una cinta.

La lectura del YAML se mantiene deliberadamente simple para que
sea fácil modificar los ejemplos o agregar nuevas máquinas.
"""

from pathlib import Path
from typing import Dict, List, Tuple

import yaml

from turing_machine import SingleTapeTM, Transition


def load_tm_from_yaml(path: str) -> Tuple[SingleTapeTM, List[str], str]:
    """Carga un archivo YAML y devuelve (mt, inputs, nombre_config).

    El formato esperado es:

    mt:
      name: "mt_reconocedora"        # opcional, solo para identificar
      states: [q0, q1, qf]
      input_alphabet: [a, b]
      tape_alphabet: [a, b, B, X, Y]
      blank: B
      initial_state: q0
      accept_states: [qf]
      transitions:
        - state: q0
          read: a
          write: a
          move: R
          next: q1
      inputs:
        - "ab"
        - "aabb"
    """
    yaml_path = Path(path)
    with yaml_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    conf = data["mt"]

    name = conf.get("name", yaml_path.stem)
    states: List[str] = list(conf["states"])
    input_alphabet: List[str] = list(conf["input_alphabet"])
    tape_alphabet: List[str] = list(conf["tape_alphabet"])
    blank_symbol: str = conf.get("blank", "B")
    initial_state: str = conf["initial_state"]
    accept_states: List[str] = list(conf["accept_states"])

    transitions_list = conf["transitions"]
    transitions: Dict[Tuple[str, str], Transition] = {}

    for t in transitions_list:
        state = t["state"]
        read = t["read"]
        write = t["write"]
        move = t["move"]
        nxt = t["next"]
        key = (state, read)
        if key in transitions:
            raise ValueError(f"Transición duplicada para ({state}, {read}) en {yaml_path}")
        transitions[key] = Transition(next_state=nxt, write=write, move=move)

    tm = SingleTapeTM(
        states=states,
        input_alphabet=input_alphabet,
        tape_alphabet=tape_alphabet,
        initial_state=initial_state,
        accept_states=accept_states,
        transitions=transitions,
        blank_symbol=blank_symbol,
    )

    inputs: List[str] = list(conf.get("inputs", []))
    return tm, inputs, name
