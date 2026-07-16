# Student Safety Locator System
#Importing required libraries
from twilio.rest import Client
from datetime import datetime
import time



# Twilio details

account_sid = #add accound sid here
auth_token = #add auth token here

client = Client(account_sid, auth_token)

twilio_number = #add twilio number here

# Student details

students = [

    {
        "name": "Arpitha",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=17.3850,78.4867",
        "parent_number": #add parent number here
    },

    {
        "name": "Anusrika",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=16.5062,80.6480",
        "parent_number": #add parent number here
    },

    {
        "name": "keerthi",
        "attendance": "Absent",
        "location": "https://maps.google.com/?q=15.8281,78.0373",
        "parent_number": #add parent number here
    },

    {
        "name": "likitha",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=17.6868,83.2185",
        "parent_number": #add parent number here
    },

    {
        "name": "Ravi",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=13.0827,80.2707",
        "parent_number": #add parent number here
    },

    {
        "name": "Shaini",
        "attendance": "Absent",
        "location": "https://maps.google.com/?q=12.9716,77.5946",
        "parent_number": #add parent number here
    },

    {
        "name": "Arun",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=11.0168,76.9558",
        "parent_number": #add parent number here
    },

    {
        "name": "Meena",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=17.0005,81.8040",
        "parent_number": #add parent number here
    },

    {
        "name": "Krithik",
        "attendance": "Present",
        "location": "https://maps.google.com/?q=16.5449,81.5212",
        "parent_number": #add parent number here
    },

    {
        "name": "Divya",
        "attendance": "Absent",
        "location": "https://maps.google.com/?q=14.4426,79.9865",
        "parent_number": #add parent number here
    }

]

# periodically sending the SMS

while True:

    print("\nSending SMS to all parents...\n")

    for student in students:

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        message_body = f"""
STUDENT SAFETY LOCATOR

Student Name: {student['name']}

Attendance: {student['attendance']}

GPS Location:
{student['location']}

Time: {current_time}

Student is safe.
"""

        # Snd SMS

        message = client.messages.create(

            body=message_body,

            from_=twilio_number,

            to=student['parent_number']

        )

        print(f"SMS sent for {student['name']}")

    print("\nAll messages sent successfully!")

    # Wait for 2hrs
    print("\nWaiting for next 2 hours...\n")

    time.sleep(7200)