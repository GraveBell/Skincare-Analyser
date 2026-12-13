
def stack_create():
    return []

def stack_push(st, item):
    st.append(item)

def stack_pop(st):
    if st:
        return st.pop()
    return None

def stack_is_empty(st):
    return len(st) == 0

def stack_items(st):
    return st[:]  


def queue_create():
    return []

def queue_enqueue(q, item):
    q.append(item)

def queue_dequeue(q):
    if q:
        return q.pop(0)
    return None

def queue_is_empty(q):
    return len(q) == 0


def bst_create():
    return None  

def bst_make_node(name, details):
    return {'key': name, 'value': details, 'left': None, 'right': None}

def bst_insert(root, name, details):
    if root is None:
        return bst_make_node(name, details)
    if name < root['key']:
        root['left'] = bst_insert(root['left'], name, details)
    else:
        root['right'] = bst_insert(root['right'], name, details)
    return root

def bst_search(root, name):
    if root is None:
        return None
    if root['key'] == name:
        return root['value']
    if name < root['key']:
        return bst_search(root['left'], name)
    else:
        return bst_search(root['right'], name)

def bst_inorder(root, out=None):
    if out is None:
        out = []
    if root is None:
        return out
    bst_inorder(root['left'], out)
    out.append((root['key'], root['value']))
    bst_inorder(root['right'], out)
    return out


    # AVL starts here for price sorting

class AVLNode:
    def __init__(self, key, product_name):
        self.key = key                # numeric score: low=1, mid=2, premium=3
        self.product_name = product_name
        self.left = None
        self.right = None
        self.height = 1


def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def avl_right_rotate(y):
    x = y.left
    T2 = x.right

    # rotate
    x.right = y
    y.left = T2

    # update heights
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def avl_left_rotate(x):
    y = x.right
    T2 = y.left

    # rotate
    y.left = x
    x.right = T2

    # update heights
    x.height = 1 + max(get_height(x.left), get_height(x.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def avl_insert(root, key, product_name):
    if not root:
        return AVLNode(key, product_name)

    if key < root.key:
        root.left = avl_insert(root.left, key, product_name)
    else:
        root.right = avl_insert(root.right, key, product_name)

    # Update height
    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # Get balance
    balance = get_balance(root)

    # Left Left
    if balance > 1 and key < root.left.key:
        return avl_right_rotate(root)

    # Right Right
    if balance < -1 and key > root.right.key:
        return avl_left_rotate(root)

    # Left Right
    if balance > 1 and key > root.left.key:
        root.left = avl_left_rotate(root.left)
        return avl_right_rotate(root)

    # Right Left
    if balance < -1 and key < root.right.key:
        root.right = avl_right_rotate(root.right)
        return avl_left_rotate(root)

    return root


def avl_inorder(root, out=None):
    if out is None:
        out = []
    if root:
        avl_inorder(root.left, out)
        out.append(root.product_name)
        avl_inorder(root.right, out)
    return out

