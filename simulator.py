"""simulator.py
Lógica de alto nivel para ejecutar simulaciones y generar reportes.

Este módulo ofrece una clase pequeña `MTSimulator` que envuelve
la máquina de Turing y produce salidas amigables por consola
y en archivos de texto dentro del directorio `output/`.
"""

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List

from turing_machine import SingleTapeTM


@dataclass
class SimulationResult:
    word: str
    accepted: bool
    final_state: str
    steps: int
    history: List[str]


class MTSimulator:
    """Envuelve una SingleTapeTM y maneja la simulación de varias cadenas."""

    def __init__(self, machine: SingleTapeTM, config_name: str) -> None:
        self.machine = machine
        self.config_name = config_name

    def run_word(self, w: str, show_ids: bool = True) -> SimulationResult:
        """Simula una sola palabra y devuelve un objeto resultado."""
        raw = self.machine.run(w)
        if show_ids:
            for i, cfg in enumerate(raw["history"]):
                print(f"ID {i:02d}: {cfg}")
        print(
            f"Resultado: {'ACEPTADA' if raw['accepted'] else 'RECHAZADA'} | "
            f"Estado final: {raw['final_state']} | Pasos: {raw['steps']}\n"
        )
        return SimulationResult(
            word=w,
            accepted=raw["accepted"],
            final_state=raw["final_state"],
            steps=raw["steps"],
            history=raw["history"],
        )

    def run_batch(self, inputs: List[str], save_report: bool = True) -> Path:
        """Simula todas las entradas y, si se desea, guarda un reporte en `output/`."""
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = output_dir / f"reporte_{self.config_name}_{timestamp}.txt"

        lines: List[str] = []
        lines.append("=" * 70)
        lines.append(f"Simulación de Máquina de Turing ({self.config_name})")
        lines.append(f"Fecha y hora: {datetime.now()}")
        lines.append("=" * 70 + "\n")

        for w in inputs:
            print(f"=== Entrada: '{w}' ===")
            raw = self.machine.run(w)
            lines.append(f"=== Entrada: '{w}' ===")
            for i, cfg in enumerate(raw["history"]):
                lines.append(f"ID {i:02d}: {cfg}")
            resumen = "ACEPTADA" if raw["accepted"] else "RECHAZADA"
            info = (
                f"Resultado: {resumen} | Estado final: {raw['final_state']} | "
                f"Pasos: {raw['steps']}\n"
            )
            print(info)
            lines.append(info)

        if save_report:
            report_path.write_text("\n".join(lines), encoding="utf-8")
        return report_path
