## Python API
`hdl_api/` es una capa de abstracción sobre el Hardware Simulator oficial. Para
cada llamada genera un `.tst` temporal, lo ejecuta en modo batch y lee el
fichero `.out`; no hace falta escribir `.cmp` a mano.

Requiere Python 3.10+, Java y haber generado `hardware/build/`:

```sh
sh hardware/build.sh
python3 playground.py  # ejemplo rápido
```

Ejemplo con la ALU:

```python
from hdl_api import ALU8, ALUOp

alu = ALU8()  # hardware/build/ALU8.hdl
result = alu.execute(ALUOp.ADD, 3, 5)

print(result.out)   # 8
print(result.ov)    # False
print(result.cout)  # False
print(result.zr)    # False
print(result.ng)    # False
```

También se puede indicar otra ruta y usar cualquier chip combinacional de
forma genérica:

```python
from hdl_api import ALU8, Chip

alu = ALU8("hardware/ALU/ALU8.hdl")
and_gate = Chip("hardware/build/And.hdl")
print(and_gate.run(a=1, b=0))  # {'out': False}
```

`Chip.run_many([...])` evalúa varios vectores de entrada en una sola invocación
del simulador. Los chips con estado (Register, RAM, CPU) se añadirán como
subclases que generen sus propias secuencias `tick`/`tock`.

Tests:

```sh
python3 -m unittest discover -s tests -v
```

## Third-party Software
`tools/hdl/` contiene la Nand2Tetris Software Suite (Nisan y Schocken,
nand2tetris.org), redistribuida sin modificar bajo su licencia original
(GNU GPL / CC BY-NC-SA 3.0). No está cubierta por la licencia de este repo.
