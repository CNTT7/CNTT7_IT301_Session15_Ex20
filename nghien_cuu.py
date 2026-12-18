"""So sánh cách nối lại nút với cách chép sang list."""

import random
import time
from chuoi_don import OrderChain


def build_chain(pairs):
    chain = OrderChain()
    for code, minutes in pairs:
        chain.add(code, minutes)
    return chain


def run_linked(pairs):
    chain = build_chain(pairs)
    return chain.sort_by_time()


def run_list(pairs):
    chain = build_chain(pairs)
    nodes = []
    current = chain.head
    while current is not None:
        nodes.append(current)
        current = current.next

    nodes = sorted(nodes, key=lambda node: node.minutes)
    chain.head = nodes[0]
    chain.tail = nodes[-1]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    chain.tail.next = None
    return len(nodes)


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    near = [(("LZ%04d" % k), k) for k in range(3000)]
    near.append(("LZ9999", 1500))
    rng = random.Random(17)
    shuffled = [(("X%04d" % k), rng.randint(0, 3000)) for k in range(3000)]

    for name, pairs in (("gần xếp", near), ("xáo trộn", shuffled)):
        start = time.perf_counter()
        run_linked(pairs)
        linked_time = time.perf_counter() - start

        start = time.perf_counter()
        run_list(pairs)
        list_time = time.perf_counter() - start

        print("%s: nối lại %.6f giây | list sorted %.6f giây" % (
            name,
            linked_time,
            list_time,
        ))
