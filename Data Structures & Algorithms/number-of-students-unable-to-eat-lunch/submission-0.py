class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        k=0 
        while k<len(students):
            if students[0]==sandwiches[0]:
                del students[0]
                del sandwiches[0]
                k=0
            else :
                students.append(students[0])
                del students[0]
                k+=1
        return len(students) if students else 0