# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, nor tolerate those who do"
# "I have not given or recieved any unauthorized aid on this assignment"
#
# Name: Param Patel
# Section: 537
# Assignment: Team Lab 2.1
# Date: 09 September 2025
testj
# interesting fact
print("A interesting fact about me is that I love fantasy football.")
print("A interesting fact about Jessie is that he is secretly a perfectionist.")
print("A interesting fact about Jacob is that he fidgets excessively.")

# voltage using ohms law

resistance = 20 # ohms
current = 5 # amps
voltage = resistance * current
print("The voltage across a conductor with resistance 20 ohms and a current of 5 amps is", voltage)

# kinetic energy of a object

mass = 100 #kg
velocity = 21 # m/s
kinetic_energy = 1/2 * (mass*(velocity**2))
print("The kinetic energy of an object with mass 100 kg and velocity 21 m/s is", kinetic_energy)

# The standard deviation of scores

import math

scores = [98, 56, 72, 85, 92, 45, 62, 77]

# find mean
mean = sum(scores) / len(scores)

# square them and find the difference then average them
squared_differences = sum((x-mean) ** 2 for x in scores) / len(scores)

#square root to find std deviation
standard_deviation = math.sqrt(squared_differences)

print(standard_deviation)


# Using newtons second law of motion find force needed to mvoe falcon 9
mass_falcon = 594054
gravity = 9.81

force = mass_falcon * gravity

print("force required to move the Space X Falcon is", force)

