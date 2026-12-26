class Solution:
    def isValid(self, s: str) -> bool:
    
        my_dict = {
            '[':']',
            '{':'}',
            '(':')'        
          
            }
        flag = False
        for c in s:
            if c in my_dict:
                flag = True
        
        if flag == False:
            return False

        my_stack = []

        for c in s:
            if c in my_dict:
                my_stack.append(c)
            else:
                if len(my_stack) == 0:
                    return False
                if c != my_dict[my_stack.pop()]:
                    return False


        if len(my_stack) != 0 : return False 
        else: return True