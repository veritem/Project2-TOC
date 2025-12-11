from src.helpers.turing_machine import TuringMachineSimulator

# ==========================================
# PROGRAM 2: k-tape DTM [cite: 268]
# ==========================================
class KTape_DTM(TuringMachineSimulator):
    def run(self, input_string, max_steps):
        """
        Simulates a deterministic k-tape machine.
        """
        print(f"Running k-tape DTM: {self.machine_name}")
        k = self.num_tapes
        # Initialize k tapes. Tape 1 has input, others are blank.
        # Track head positions for k tapes.
        # TODO: STUDENT IMPLEMENTATION NEEDED
        # 1. Read characters under all k heads.
        # 2. Find matching transition (Look for exact match first, then Wildcard *) [cite: 275-277].
        # 3. Update tapes, move heads, change state.
        # 4. Print state of tapes as per Output requirements [cite: 281-282].
        tapes = []
        heads = [0] * k
        tapes.append(list(input_string))
        for _ in range(1, k):
            tapes.append(["_"])
        state = self.start_state
        step = 0
        while step < max_steps:
            print(f"Step {step}, State = {state}")
            for i in range(k):
                tape = tapes[i]
                head = heads[i]
                if head >= len(tape):
                    tape.extend(["_"] * (head - len(tape) + 1))
                s = ""
                for j, ch in enumerate(tape):
                    if j == head:
                        s += " " + ch
                    else:
                        s += ch
                print(f"Tape {i + 1}: {s}")
            current_sysm = []
            for i in range(k):
                head = heads[i]
                tape = tapes[i]
                if head < 0 or head >= len(tape):
                    current_sysm.append("_")
                else:
                    current_sysm.append(tape[head])
            transitions = self.transitions.get(state, [])
            chosen = None
            for transition in transitions:
                pattern = transition['read']
                passed = True
                for i in range(k):
                    if pattern[i] != "*" and pattern[i] != current_sysm[i]:
                        passed = False
                        break
                if passed:
                    chosen = transition
                    break
            if chosen is None:
                print("No valid transition")
                return
            write = chosen['write']
            moves = chosen['move']
            new_state = chosen['next']
            for i in range(k):
                head = heads[i]
                tape = tapes[i]
                if write[i] != "*":
                    if head < 0:
                        tape.insert(0, write[i])
                        heads[i] = 0
                    else:
                        while head >= len(tape):
                            tape.append("_")
                        tape[head] = write[i]
            for i in range(k):
                if moves[i] == "L":
                    heads[i] -= 1
                    if heads[i] < 0:
                        tapes[i].insert(0, "_")
                        heads[i] = 0
                elif moves[i] == "R":
                    heads[i] += 1
                    if heads[i] >= len(tapes[i]):
                        tapes[i].append("_")
            state = new_state
            step += 1
