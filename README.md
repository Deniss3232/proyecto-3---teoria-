# Simulador de Máquina de Turing (versión modificada)

Este proyecto implementa un **simulador de Máquinas de Turing de una cinta**
usando archivos de configuración en formato YAML.

## Estructura principal

- `main.py`: punto de entrada. Lee la ruta del YAML y lanza la simulación.
- `parser.py`: carga el archivo YAML y construye la máquina.
- `turing_machine.py`: define la clase `SingleTapeTM` y la clase `Transition`.
- `simulator.py`: orquesta la simulación sobre varias entradas y genera reportes.
- `examples/`: contiene configuraciones de ejemplo (reconocedora, alteradora, etc.).
- `output/`: aquí se guardan los reportes de ejecución en texto plano.

## Requisitos

- Python 3.10 o superior (recomendado).
- Dependencias del archivo `requirements.txt` (principalmente `pyyaml`).

Para instalarlas:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar

Ejemplo con una MT reconocedora:

```bash
python main.py examples/mt_reconocedora.yaml
```

Ejemplo con una MT alteradora:

```bash
python main.py examples/mt_alteradora_swap.yaml
```

Si ejecutas simplemente:

```bash
python main.py
```

se utilizará por defecto `examples/mt_simple_test.yaml`.

Al finalizar la simulación se generará un archivo de reporte en la carpeta
`output/` con las descripciones instantáneas y el resultado (aceptada/rechazada)
para cada cadena de entrada.
