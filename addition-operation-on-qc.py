from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import SamplerV2 as Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit.visualization import plot_histogram

from qiskit import QuantumRegister, QuantumCircuit, ClassicalRegister
q = QuantumRegister(7)
c = ClassicalRegister(3)
qc = QuantumCircuit(q,c)

#*********************************************
#first number description: 

qc.x(q[0])
qc.x(q[1])

#*********************************************

#*********************************************
#second number description: 

#qc.x(q[2])
#qc.x(q[3])

#*********************************************
qc.barrier()

qc.cx(q[0],q[4])
qc.cx(q[2],q[4])
qc.ccx(q[0],q[2],q[5])

qc.barrier()

qc.ccx(q[1],q[5],q[6])
qc.ccx(q[3],q[5],q[6])
qc.cx(q[1],q[5])
qc.cx(q[3],q[5])
qc.ccx(q[1],q[3],q[6])

qc.barrier()

qc.measure(q[4],c[0])
qc.measure(q[5],c[1])
qc.measure(q[6],c[2])

#qc.draw('mpl')  #circuit visualization

# Backend ve transpile
backend = AerSimulator()
pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_qc = pm.run(qc)

# Sampler (V2)
sampler = Sampler(mode=backend)
job = sampler.run([isa_qc])
result = job.result()

counts = result[0].join_data().get_counts()
#print("Counts:", counts)

shots = sum(counts.values())
probs = {bit: cnt / shots for bit, cnt in counts.items()}
print("Probabilities:", probs)

plot_histogram(probs)
