class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        map = defaultdict(int)
        stuLength = len(students)
        for i in range(stuLength):
            if students[i] == 0:
                map[0] += 1
            elif students[i] == 1:
                map[1] += 1

        #counted
        count = stuLength
        for i in range(len(sandwiches)):
            if sandwiches[i] == 0 and map[0] != 0:
                map[0] -= 1
                stuLength -=1
            elif sandwiches[i] == 1 and map[1] != 0:
                map[1] -= 1
                stuLength -=1
            else:
                break
        

        return stuLength
            