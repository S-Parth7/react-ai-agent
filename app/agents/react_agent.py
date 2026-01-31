from app.core.llm import LLM
from app.tools.file_reader import read_file
from app.tools.calculator import calculate


class ReActAgent:
    def __init__(self):
        self.llm=LLM(temperature=0.2)

    def run(self, task, max_steps=5):
        history = ""
        for _ in range(max_steps):
            prompt = f"""

            You are an AI agent using the ReAct pattern.

            You can use:
            1. read_file(path)
            2. calculate(expression)

            Follow this format:
            Thought:
            Action:
            Final:

            Task: {task}
            History: {history}
            """
            response = self.llm.chat(prompt)

            history += response + "\n"

            if "Final: " in response:
                return history

            if "Action: " in response:
                action = response.replace("Action: ", "").strip()

                if "read_file" in action:
                    arg = action[action.find("(") +1 : action.rfind(")")]
                    obs = read_file(arg.strip('"'))
                
                elif "calculate" in action:
                    arg = action[action.find("(") +1 : action.rfind(")")]
                    obs = calculate(arg)
                
                else:
                    obs = "Unknown Tool"
                
                history += f"Observation: {obs}\n"
            
        return history+ "Final: Max steps reached"