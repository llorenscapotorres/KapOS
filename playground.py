from hdl_api import ALU8, ALUOp

alu = ALU8()
result = alu.execute(ALUOp.ADD, 200, 70)

print(result)
print(f"200 + 70 = {result.out}")
print(f"ov={result.ov} cout={result.cout} zr={result.zr} ng={result.ng}")
