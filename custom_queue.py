
import random


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the first item."""
        if self.is_empty():
            return None

        return self.items.pop(0)

    def peek(self):
        """Return the first item without removing it."""
        if self.is_empty():
            return None

        return self.items[0]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """
        Randomly select a winner and dequeue all customers
        up to and including the winner.
        """
        if self.is_empty():
            return None

        winner_index = random.randrange(len(self.items))

        for _ in range(winner_index + 1):
            winner = self.dequeue()

        print(f"Congratulations, {winner}! You won the raffle!")

        return winner
