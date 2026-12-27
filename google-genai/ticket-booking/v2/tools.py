import uuid

from db import find, insert_one, update_one


def search_shows(movie: str = "", city: str = "") -> dict:
    shows = []
    for show in find("shows", {}):
        same_movie = not movie.strip() or show["movie"].lower() == movie.strip().lower()
        same_city = not city.strip() or show["city"].lower() == city.strip().lower()
        if same_movie and same_city:
            shows.append(show)
    return {"shows": shows}


def book_tickets(show_id: str, seats: int) -> dict:
    matches = find("shows", {"_id": show_id})
    if not matches:
        return {"error": "No show with that id"}
    show = matches[0]
    if seats < 1:
        return {"error": "Seats must be at least 1"}
    if seats > show["seats_left"]:
        return {"error": f"Only {show['seats_left']} seats left"}

    total = show["price"] * seats
    booking = {"_id": uuid.uuid4().hex[:8], "show_id": show_id, "seats": seats, "total": total}
    update_one("shows", {"_id": show_id}, {"seats_left": show["seats_left"] - seats})
    insert_one("bookings", booking)
    return {"booking": booking}


def cancel_booking(booking_id: str) -> dict:
    matches = find("bookings", {"_id": booking_id.strip().lower()})
    if not matches:
        return {"error": "No booking with that id"}
    booking = matches[0]
    if booking.get("status") == "cancelled":
        return {"error": "This booking is already cancelled"}

    show = find("shows", {"_id": booking["show_id"]})[0]
    update_one("bookings", {"_id": booking["_id"]}, {"status": "cancelled"})
    update_one("shows", {"_id": show["_id"]}, {"seats_left": show["seats_left"] + booking["seats"]})
    return {"cancelled": booking["_id"], "movie": show["movie"], "seats": booking["seats"]}
