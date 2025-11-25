class TicketQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.tickets = [None] * capacity
        self.start = -1
        self.end = -1

    def queue_full(self):
        return self.end == self.capacity - 1

    def queue_empty(self):
        return self.start == -1 or self.start > self.end

    def add_ticket(self, ticket_number):
        if self.queue_full():
            print(f"Queue at maximum capacity. Cannot add ticket {ticket_number}")
            return

        if self.start == -1:
            self.start = 0

        self.end += 1
        self.tickets[self.end] = ticket_number
        print(f"Ticket {ticket_number} added to queue")

    def process_ticket(self):
        if self.queue_empty():
            print("No tickets in queue to process")
            return

        current_ticket = self.tickets[self.start]
        print(f"Now serving: {current_ticket}")
        self.start += 1

    def current_size(self):
        if self.queue_empty():
            return 0
        return (self.end - self.start + 1)

    def show_queue(self):
        if self.queue_empty():
            print("Ticket queue is currently empty")
        else:
            print("Tickets waiting in queue:", self.tickets[self.start:self.end + 1])

    def queue_status(self):
        print(f"Queue size: {self.current_size()}/{self.capacity}")
        print(f"Full: {self.queue_full()}")
        print(f"Empty: {self.queue_empty()}")

# Demo of the Ticket Queue System
print("=== Ticket Management System ===")
ticket_system = TicketQueue(4)

print("\n--- Adding tickets to queue ---")
ticket_system.add_ticket("TK-1001")
ticket_system.add_ticket("TK-1002")
ticket_system.add_ticket("TK-1003")

print("\n--- Current queue status ---")
ticket_system.show_queue()
ticket_system.queue_status()

print("\n--- Processing tickets ---")
ticket_system.process_ticket()
ticket_system.process_ticket()

print("\n--- Queue after processing ---")
ticket_system.show_queue()
ticket_system.queue_status()

print("\n--- Adding more tickets ---")
ticket_system.add_ticket("TK-1004")
ticket_system.add_ticket("TK-1005")

print("\n--- Final queue status ---")
ticket_system.show_queue()
ticket_system.queue_status()