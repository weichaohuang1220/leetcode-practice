from dataclasses import dataclass

"""
Clarification:
Vehicle size: unlimited
Spot size : unlimited
Pricing: hourly 2$/h
Entry gates:1
"""

"""
Entities:
Vehicles(plate, size)
Spot(id , size, vehicles)
Ticket(id, vehicle, spot,entry)
PricingStratgy: hourly rate
Parking lot: park(vehicle) -> Ticket; leave(ticket_id)->fee

"""
@dataclass
class Vehicle:
    plate: str
    size: int


@dataclass
class Spot:
    id: str
    size: int
    vehicle: Vehicle | None = None


@dataclass
class Ticket:
    id: int
    vehicle: Vehicle
    spot: Spot


class PricingStrategy:
    def fee(self, hours):
        return min(hours, 5) * 2


class ParkingLot:
    def __init__(self, spots, pricing):
        self.spots = spots
        self.pricing = pricing
        self.tickets = {}
        self.next_id = 1

    def park(self, vehicle):
        for spot in self.spots:
            if spot.vehicle is None and spot.size >= vehicle.size:
                ticket = Ticket(self.next_id, vehicle, spot)
                self.next_id += 1
                spot.vehicle = vehicle
                self.tickets[ticket.id] = ticket
                return ticket
        return None

    def leave(self, ticket_id, hours):
        ticket = self.tickets[ticket_id]
        fee = self.pricing.fee(hours)
        ticket.spot.vehicle = None
        del self.tickets[ticket_id]
        return fee