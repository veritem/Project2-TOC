from src.helpers.turing_machine import TuringMachineSimulator, BLANK, DIR_L, DIR_R


# ==========================================
# PROGRAM 1: Nondeterministic TM [cite: 137]
# ==========================================
class NTM_Tracer(TuringMachineSimulator):
    def run(self, input_string, max_depth):
        """
        Performs a Breadth-First Search (BFS) trace of the NTM.
        Ref: Section 4.1 "Trees as List of Lists" [cite: 146]
        """
        print(f"Tracing NTM: {self.machine_name} on input '{input_string}'")

        # Initial Configuration: ["", start_state, input_string]
        # Note: Represent configuration as triples (left, state, right) [cite: 156]
        initial_config = ["", self.start_state, input_string]

        # The tree is a list of lists of configurations
        self.tree = [[initial_config]]
        self.parent_map = {}

        depth = 0
        accepted = False

        while depth < max_depth and not accepted:
            current_level = self.tree[-1]
            next_level = []
            all_rejected = True

            # TODO: STUDENT IMPLEMENTATION NEEDED
            # 1. Iterate through every config in current_level.
            for idx, config in enumerate(current_level):
                left, state, right = config

                # 2. Check if config is Accept (Stop and print success) [cite: 179]
                if state == self.accept_state:
                    print(f"String accepted in {depth} transitions.")
                    self.print_trace_path((depth, idx))
                    return

                # 3. Check if config is Reject (Stop this branch only) [cite: 181]
                if state == self.reject_state:
                    continue

                # 4. If not Accept/Reject, find valid transitions in self.transitions.
                head_symbol = right[0] if right else BLANK
                transitions = self.get_transitions(state, (head_symbol,))

                # 5. If no explicit transition exists, treat as implicit Reject.
                if not transitions:
                    child = [left, self.reject_state, right]
                    child_idx = len(next_level)
                    next_level.append(child)
                    self.parent_map[(depth + 1, child_idx)] = (depth, idx)
                    all_rejected = False
                    continue

                # 6. Generate children configurations and append to next_level[cite: 148].
                for transition in transitions:
                    next_state = transition["next"]
                    write_symbol = transition["write"][0]
                    move_dir = transition["move"][0]

                    tail = right[1:] if right else ""
                    written = write_symbol + tail

                    if move_dir == DIR_R:
                        new_left = left + written[0]
                        new_right = written[1:] if len(written) > 0 else BLANK
                    elif move_dir == DIR_L:
                        if left:
                            new_head = left[-1]
                            new_left = left[:-1]
                        else:
                            new_head = BLANK
                            new_left = ""
                        new_right = new_head + written
                    else:
                        new_left = left
                        new_right = written

                    child = [new_left, next_state, new_right]
                    child_idx = len(next_level)
                    next_level.append(child)
                    self.parent_map[(depth + 1, child_idx)] = (depth, idx)
                    all_rejected = False

                    if next_state == self.accept_state:
                        self.tree.append(next_level)
                        depth += 1
                        print(f"String accepted in {depth} transitions.")
                        self.print_trace_path((depth, child_idx))
                        return

            # Placeholder for logic:
            if not next_level and all_rejected:
                # TODO: Handle "String rejected" output [cite: 258]
                print(f"String rejected in {depth} steps.")
                break

            self.tree.append(next_level)
            depth += 1

        if depth >= max_depth:
            print(f"Execution stopped after {max_depth} steps.")  # [cite: 259]

    def print_trace_path(self, final_node):
        """
        Backtrack and print the path from root to the accepting node.
        Ref: Section 4.2 [cite: 165]
        """

        path = []
        curr = final_node

        while curr:
            path.append(curr)
            curr = self.parent_map.get(curr)

        path.reverse()

        for level, index in path:
            left, state, right = self.tree[level][index]
            head = right[0] if right else BLANK
            rest = right[1:] if right else ""

            print(f"{left},{state},{head},{rest}")
