"""Cosmic Cupcake Factory - zero gravity, maximum sprinkles."""
import random

FLAVOURS = ["Nebula Nutmeg", "Moon Cheese", "Stardust Strawberry", "Void Vanilla",
            "Meteor Malt", "Orbit Orange", "Black Hole Brownie"]
TOPPINGS = ["starlight sprinkles", "comet crumbs", "nebula drizzle",
            "astronaut-approved glitter", "a tiny flag"]
WEIRDNESS = ["mildly radioactive (flavour only)", "floats for 3-5 business days",
             "tastes like a Tuesday", "certified galaxy-fresh"]

def bake() -> str:
    return (f"{random.choice(FLAVOURS)} cupcake, topped with "
            f"{random.choice(TOPPINGS)}. {random.choice(WEIRDNESS).capitalize()}.")

if __name__ == "__main__":
    for i in range(3):
        print(f"Cupcake #{i+1}: {bake()}")
