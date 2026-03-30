import math

class BooleanRetrievalModel:
    """Implements Boolean retrieval operations (AND, OR, NOT) on postings lists."""
    
    @staticmethod
    def and_operation(posting_1, posting_2):
        '''
        The IR Twist (Skip Pointers): 
        Say that the text data is heavily skewed (e.g., the word "the" is in every document, but "xylophone" is in one). 
        If we are comparing a massive list to a tiny list, advancing one by one is slow. 
        So to tackle this we use a skip pointer using sqrt{L} (where L is the length of the list). 
        If the next skip pointer is still less than the current item in the other list, we can jump ahead by sqrt{L} instead of one.
        
        Time Complexity: Worst case O(x + y) where x and y are the lengths of the lists. 
        With skip pointers, the average case is often much faster, approaching O(sqrt(x) + sqrt(y)) in practice.
        '''
        result = []
        p1, p2 = 0, 0
        
        p1_skip = int(math.sqrt(len(posting_1))) if len(posting_1) > 0 else 1
        p2_skip = int(math.sqrt(len(posting_2))) if len(posting_2) > 0 else 1

        while p1 < len(posting_1) and p2 < len(posting_2):
            p1_item = posting_1[p1]
            p2_item = posting_2[p2]
            
            if p1_item == p2_item:
                result.append(p1_item)
                p1 += 1
                p2 += 1
            
            elif p1_item > p2_item:
                if p2 + p2_skip < len(posting_2) and posting_2[p2 + p2_skip] <= p1_item:
                    p2 += p2_skip
                else:
                    p2 += 1
            else:
                if p1 + p1_skip < len(posting_1) and posting_1[p1 + p1_skip] <= p2_item:
                    p1 += p1_skip
                else:
                    p1 += 1

        return result
    
    @staticmethod
    def or_operation(posting_1, posting_2):
        '''
        Time Complexity: Strictly O(x + y). 
        We must look at every element at least once to build the combined list.
        '''
        result = []
        p1, p2 = 0, 0

        while p1<len(posting_1) and p2<len(posting_2):
            if posting_1[p1] == posting_2[p2]:
                result.append(posting_1[p1])
                p1+=1
                p2+=1
            
            elif posting_1[p1] < posting_2[p2]:
                result.append(posting_1[p1])
                p1+=1
            else:
                result.append(posting_2[p2])
                p2+=1

        if p1 < len(posting_1):
            result.extend(posting_1[p1:])

        if p2 < len(posting_2):
            result.extend(posting_2[p2:])

        return result
    
    @staticmethod
    def not_operation(posting, indexed_docIds):
        '''
        Time Complexity: O(x + y) where x and y are the lengths of the lists. 
        We must look at every element in both lists to determine which documents to exclude.
        '''

        if not posting:
            return indexed_docIds
        
        result = []
        p1, p2 = 0, 0

        while p1 < len(posting) and p2 < len(indexed_docIds):

            if p1 >= len(posting):
                result.extend(indexed_docIds[p2:])
                break

            if posting[p1] == indexed_docIds[p2]:
                p1 += 1
                p2 += 1
            elif indexed_docIds[p2] < posting[p1]:
                result.append(indexed_docIds[p2])
                p2 += 1
            else:
                p1 += 1

        return result
