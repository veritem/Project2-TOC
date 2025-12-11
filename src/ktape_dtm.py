from src.helpers.turing_machine import TuringMachineSimulator, BLANK, WILDCARD, DIR_L, DIR_R, DIR_S

# ==========================================
# PROGRAM 2: k-tape DTM [cite: 268]
# ==========================================
class KTape_DTM(TuringMachineSimulator):
    def run(self, input_string, max_steps):
        """
        Simulates a deterministic k-tape machine.
        """
        print(f"Running k-tape DTM: {self.machine_name} on input {input_string}")
        k = self.num_tapes

        tapes = []
        heads = [0] * k

        tapes.append(list(input_string) if input_string else [BLANK])
        for _ in range(1, k):
            tapes.append([BLANK])

        state = self.start_state
        step = 0

        while step < max_steps:
            if state == self.accept_state:
                print(f"Machine halted in accept state: {state}")
                for i in range(k):
                    tape = tapes[i]
                    head = heads[i]
                    s = ""
                    for j, ch in enumerate(tape):
                        if j == head:
                            s += " " + ch
                        else:
                            s += ch
                    print(f"Tape {i + 1}: {s}")
                return

            if state == self.reject_state:
                print(f"Machine halted in reject state: {state}")
                for i in range(k):
                    tape = tapes[i]
                    head = heads[i]
                    s = ""
                    for j, ch in enumerate(tape):
                        if j == head:
                            s += " " + ch
                        else:
                            s += ch
                    print(f"Tape {i + 1}: {s}")
                return

            print(f"Step {step}, State = {state}")
            for i in range(k):
                tape = tapes[i]
                head = heads[i]
                if head >= len(tape):
                    tape.extend([BLANK] * (head - len(tape) + 1))

                s = ""
                for j, ch in enumerate(tape):
                    if j == head:
                        s += " " + ch
                    else:
                        s += ch
                print(f"Tape {i + 1}: {s}")

            read_symbols = []
            for i in range(k):
                head = heads[i]
                tape = tapes[i]
                if head < 0 or head >= len(tape):
                    read_symbols.append(BLANK)
                else:
                    read_symbols.append(tape[head])
            read_symbols = tuple(read_symbols)

            possible = self.get_transitions(state, read_symbols)

            if not possible:
                print("No valid transition")
                return

            chosen = possible[0]

            write = chosen["write"]
            moves = chosen["move"]
            new_state = chosen["next"]

            for i in range(k):
                head = heads[i]
                tape = tapes[i]
                sym_to_write = write[i]

                if sym_to_write != WILDCARD:
                    if head < 0:
                        tape.insert(0, sym_to_write)
                        heads[i] = 0
                    else:
                        while head >= len(tape):
                            tape.append(BLANK)
                        tape[head] = sym_to_write

            for i in range(k):
                move = moves[i]
                if move == DIR_L:
                    heads[i] -= 1
                    if heads[i] < 0:
                        tapes[i].insert(0, BLANK)
                        heads[i] = 0
                elif move == DIR_R:
                    heads[i] += 1
                    if heads[i] >= len(tapes[i]):
                        tapes[i].append(BLANK)
                elif move == DIR_S:
                    pass
                else:
                    raise ValueError(f"Invalid move direction: {move}")

            state = new_state
            step += 1

        print(f"Reached max steps ({max_steps}) without halting.")
