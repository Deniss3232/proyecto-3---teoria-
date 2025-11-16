"""tmachine.py
Módulo central: define la Máquina de Turing de una cinta.

La idea es mantener el código lo más claro posible para estudiantes:
- Una sola clase `SingleTapeTM` que sabe simular una MT.
- Una pequeña clase `Transition` para guardar la info de δ.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


@dataclass
class Transition:
    """Representa una transición de una MT de una cinta.

    Attributes:
        next_state: estado al que se pasa.
        write: símbolo que se escribe en la posición actual.
        move: movimiento del cabezal ('L', 'R' o 'S').
    """

    next_state: str
    write: str
    move: str  # 'L', 'R' o 'S'


class SingleTapeTM:
    """Implementación sencilla de una Máquina de Turing de una cinta.

    Esta clase no sabe nada del formato YAML: simplemente recibe
    el conjunto de estados, alfabetos y la tabla de transiciones
    ya construida por el módulo de parsing.
    """

    def __init__(
        self,
        states: List[str],
        input_alphabet: List[str],
        tape_alphabet: List[str],
        initial_state: str,
        accept_states: List[str],
        transitions: Dict[Tuple[str, str], Transition],
        blank_symbol: str = "B",
    ) -> None:
        self.states = list(states)
        self.input_alphabet = list(input_alphabet)
        self.tape_alphabet = list(tape_alphabet)
        self.initial_state = initial_state
        self.accept_states = set(accept_states)
        self.transitions = transitions
        self.blank_symbol = blank_symbol

        # Estos atributos se usan solo mientras corre una simulación
        self._tape: List[str] = []
        self._head: int = 0
        self._state: str = initial_state

    # ---------------------------------------------------------------
    # Utilidades internas
    # ---------------------------------------------------------------
    def _reset(self, w: str) -> None:
        """Coloca la palabra de entrada `w` en la cinta y reinicia la MT."""
        self._tape = list(w) if w else [self.blank_symbol]
        self._head = 0
        self._state = self.initial_state

    def _read(self) -> str:
        """Lee el símbolo bajo el cabezal, expandiendo la cinta si hace falta."""
        if self._head < 0:
            self._tape.insert(0, self.blank_symbol)
            self._head = 0
        if self._head >= len(self._tape):
            self._tape.append(self.blank_symbol)
        return self._tape[self._head]

    def _write(self, symbol: str) -> None:
        self._tape[self._head] = symbol

    def _move(self, direction: str) -> None:
        if direction == "L":
            self._head -= 1
        elif direction == "R":
            self._head += 1
        # 'S' significa quedarse en el mismo lugar

    # ---------------------------------------------------------------
    # API pública de simulación
    # ---------------------------------------------------------------
    def format_configuration(self) -> str:
        """Devuelve una descripción instantánea legible por humanos."""
        chunks: List[str] = []
        for i, sym in enumerate(self._tape):
            if i == self._head:
                chunks.append(f"[{sym}]")
            else:
                chunks.append(f" {sym} ")
        tape_str = "".join(chunks)
        return f"Estado: {self._state} | Cinta: {tape_str}"

    def step(self) -> bool:
        """Ejecuta un solo paso de la MT.

        Retorna True si se aplicó una transición,
        False si ya no hay transición definida y la máquina se detiene.
        """
        current_symbol = self._read()
        key = (self._state, current_symbol)
        transition: Optional[Transition] = self.transitions.get(key)

        if transition is None:
            return False

        # Aplicar δ(q, a) = (q', b, M)
        self._write(transition.write)
        self._move(transition.move)
        self._state = transition.next_state
        return True

    def run(self, w: str, max_steps: int = 10_000) -> dict:
        """Simula la MT sobre la palabra `w`.

        Devuelve un diccionario con:
            - accepted (bool)
            - final_state (str)
            - steps (int)
            - history (lista de descripciones instantáneas)
        """
        self._reset(w)
        history: List[str] = [self.format_configuration()]
        steps = 0

        while steps < max_steps:
            progressed = self.step()
            if not progressed:
                break
            steps += 1
            history.append(self.format_configuration())
            # Opcional: detenernos apenas lleguemos a un estado de aceptación
            if self._state in self.accept_states:
                break

        accepted = self._state in self.accept_states
        return {
            "accepted": accepted,
            "final_state": self._state,
            "steps": steps,
            "history": history,
        }
