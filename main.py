"""main.py
Punto de entrada del simulador de Máquinas de Turing de una cinta.

Ejemplos de uso desde la terminal:

    python main.py examples/mt_reconocedora.yaml
    python main.py examples/mt_alteradora_swap.yaml

Si no se proporciona ninguna ruta, se usa `examples/mt_simple_test.yaml`
por defecto.
"""

import sys
from pathlib import Path

from parser import load_tm_from_yaml
from simulator import MTSimulator


def main(argv: list[str]) -> int:
    if len(argv) >= 2:
        yaml_path = Path(argv[1])
    else:
        yaml_path = Path("examples/mt_simple_test.yaml")

    if not yaml_path.exists():
        print(f"No se encontró el archivo YAML: {yaml_path}")
        return 1

    machine, inputs, name = load_tm_from_yaml(str(yaml_path))
    sim = MTSimulator(machine, config_name=name)

    if not inputs:
        print("Advertencia: no hay entradas definidas en el YAML (clave 'inputs').")
        return 0

    print(f"Usando configuración: {name} ({yaml_path})\n")
    sim.run_batch(inputs, save_report=True)
    print("Simulación completada. Revisa la carpeta 'output' para ver el reporte.")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main(sys.argv))
