class Solution:
    def isValid(self, s: str) -> bool:
        
        string = []
        if len(s) > 1:
            for char in s:
                if char in "{[(":
                    string.append(char)
                elif char in ")}]" and len(string) >= 1:
                    if char == ")" and string[-1] != "(":
                        return False
                    elif char == ")" and string[-1] == "(":
                        string.pop()
                    elif char == "]" and string[-1] != "[":
                        return False
                    elif char == "]" and string[-1] == "[":
                        string.pop()
                    elif char == "}" and string[-1] != "{":
                        return False
                    elif char == "}" and string[-1] == "{":
                        string.pop()
                else:
                    return False
        else:
            return False 
        
        if not string:
            return True
        else:
            return False
                

