from bcc import BPF
import time

# BPF program in Cbpf_source = r"""
int trace_python(struct pt_regs *ctx) {
    bpf_trace_printk("Python frame executed!\n");
    return 0;
}
"""

# Load BPF code
b = BPF(text=bpf_source)

# Attach uprobe to CPython's internal function
b.attach_uprobe(
    name="/usr/bin/python3",
    sym="PyEval_EvalFrame"
)

print("Tracing Python function calls... Press Ctrl-C to stop.")

# Print trace output
while True:
    try:
        b.trace_print()
    except KeyboardInterrupt:
        break


