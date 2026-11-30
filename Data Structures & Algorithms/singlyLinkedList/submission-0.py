from typing import List

# 1. Créer la classe pour représenter un maillon (Node)
class Node:
    def __init__(self, val: int, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    def __init__(self):
        # Au départ, la liste est vide
        self.head = None

    def get(self, index: int) -> int:
        curr = self.head
        k = 0
        while curr and k < index:
            curr = curr.next
            k += 1
        # Retourner la valeur du nœud, pas le nœud lui-même
        return curr.val if curr else -1

    def insertHead(self, val: int) -> None:
        # Le nouveau nœud pointe vers l'ancienne tête et devient la nouvelle tête
        new_node = Node(val, self.head)
        self.head = new_node

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        # Si la liste est vide, le nouveau nœud devient la tête
        if not self.head:
            self.head = new_node
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def remove(self, index: int) -> bool:
        if not self.head or index < 0:
            return False
        
        # Cas particulier : suppression de la tête (index 0)
        if index == 0:
            self.head = self.head.next
            return True
        
        # On s'arrête juste AVANT le nœud à supprimer (index - 1)
        curr = self.head
        k = 0
        while curr and k < index - 1:
            curr = curr.next
            k += 1
            
        # Vérifier que le nœud précédent et le nœud à supprimer existent
        if curr and curr.next:
            curr.next = curr.next.next
            return True
            
        return False

    def getValues(self) -> List[int]:
        res = []
        # Utiliser curr pour ne pas écraser self.head
        curr = self.head
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res
