class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name, function, declaration):
        self.tools[name] = {
            "function": function,
            "declaration": declaration
        }

    def get_function(self, name):
        return self.tools[name]["function"]

    def get_declarations(self):
        return [
            tool["declaration"]
            for tool in self.tools.values()
        ]
    