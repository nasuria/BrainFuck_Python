from brainfuck.memory import Memory


class BrainfuckRunner:
    class Instruction:
        command: str|None = None
        command_number: int = 0
        next: BrainfuckRunner.Instruction|None = None
        matting_bracket: BrainfuckRunner.Instruction|None = None

        def __init__(self,
                    command:str,
                    command_number:int = 1,
                    matting_bracket: BrainfuckRunner.Instruction|None = None
                    ) -> None:
            self.command = command
            self.command_number = command_number
            self.matting_bracket = matting_bracket
            self.next = None
            return


    memory: Memory|None = None
    length: int = 0
    next_instruction: BrainfuckRunner.Instruction|None = None
    ran_instructions_num: int = 0
    left_instruction: BrainfuckRunner.Instruction|None = None
    right_instruction: BrainfuckRunner.Instruction|None = None


    def __init__(self) -> None:
        pass





def just_run(code:str, file_path = None):
    pass


