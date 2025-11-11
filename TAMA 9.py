class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Inserta un valor en su posición correcta
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, current, value):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert_recursive(current.left, value)
        elif value > current.value:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert_recursive(current.right, value)
        # Si es igual, no hace nada (no se permiten duplicados)

    # Busca un valor en el árbol
    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, current, value):
        if current is None:
            return None
        if value == current.value:
            return current
        elif value < current.value:
            return self._search_recursive(current.left, value)
        else:
            return self._search_recursive(current.right, value)

    # Elimina un nodo del árbol
    def remove(self, value):
        self.root = self._remove_recursive(self.root, value)

    def _remove_recursive(self, current, value):
        if current is None:
            return None

        if value < current.value:
            current.left = self._remove_recursive(current.left, value)
        elif value > current.value:
            current.right = self._remove_recursive(current.right, value)
        else:
            # Caso 1: sin hijos
            if current.left is None and current.right is None:
                return None
            # Caso 2: un solo hijo
            elif current.left is None:
                return current.right
            elif current.right is None:
                return current.left
            # Caso 3: dos hijos
            else:
                min_larger_node = self._find_min(current.right)
                current.value = min_larger_node.value
                current.right = self._remove_recursive(current.right, min_larger_node.value)

        return current

    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node

    # Recorridos: inorden, preorden, postorden
    def transversal(self, format="inorden"):
        if format == "inorden":
            return self._inorder(self.root, [])
        elif format == "preorden":
            return self._preorder(self.root, [])
        elif format == "postorden":
            return self._postorder(self.root, [])
        else:
            raise ValueError("Formato no válido. Usa: inorden, preorden o postorden.")

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.value)
            self._preorder(node.left, result)
            self._preorder(node.right, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.value)
        return result


# Ejemplo de uso:
if __name__ == "__main__":
    bst = BinarySearchTree()
    bst.insert(50)
    bst.insert(30)
    bst.insert(70)
    bst.insert(20)
    bst.insert(40)
    bst.insert(60)
    bst.insert(80)

    print("Inorden:", bst.transversal("inorden"))
    print("Preorden:", bst.transversal("preorden"))
    print("Postorden:", bst.transversal("postorden"))

    print("Buscar 40:", bst.search(40).value if bst.search(40) else "No encontrado")

    bst.remove(70)
    print("Inorden tras eliminar 70:", bst.transversal("inorden"))
