"""Offline queue model for the mobile acceptance exercise."""


def flush(queue, send):
    while queue:
        item = queue.pop(0)
        send(item)
