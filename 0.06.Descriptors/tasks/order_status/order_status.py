from enum import Enum


class OrderStatus(Enum):
    NEW = "new"
    PAID = "paid"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    def next_states(self) -> set[OrderStatus]:
        allowed_states: set[OrderStatus] = set()

        if self.value == "new":
            allowed_states = allowed_states | {OrderStatus.PAID, OrderStatus.CANCELLED}

        elif self.value == "paid":
            allowed_states = allowed_states | {OrderStatus.DELIVERED, OrderStatus.CANCELLED}

        return allowed_states

    def can_move_to(self, other: OrderStatus) -> bool:
        return other in self.next_states()

    def is_final(self) -> bool:
        return not self.next_states()

    @staticmethod
    def is_valid_path(states: list[OrderStatus]) -> bool:
        if not states:
            return True

        order = states[0]

        for state in states[1:]:
            if order.can_move_to(state):
                order = state
            else:
                return False

        return True
