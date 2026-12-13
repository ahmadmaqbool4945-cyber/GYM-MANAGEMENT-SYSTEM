import json
import os
from datetime import date


# =====================================
# BASE CLASS
# =====================================

class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display_info(self):
        return f"Name: {self.name}, Phone: {self.phone}"


# =====================================
# MEMBER CLASS
# =====================================

class Member(Person):
    def __init__(self, name, phone, member_id, plan):
        super().__init__(name, phone)
        self.__member_id = member_id
        self.plan = plan
        self.join_date = str(date.today())

    @property
    def member_id(self):
        return self.__member_id

    def to_dict(self):
        return {
            "member_id": self.__member_id,
            "name": self.name,
            "phone": self.phone,
            "plan": self.plan,
            "join_date": self.join_date,
        }

    def display_info(self):
        return (
            f"ID: {self.__member_id} | Name: {self.name} | "
            f"Phone: {self.phone} | Plan: {self.plan}"
        )


# =====================================
# MEMBER MANAGEMENT CLASS
# =====================================

class MemberManagement:
    FILE = "members.json"

    def load_members(self):
        if not os.path.exists(self.FILE):
            return []

        try:
            with open(self.FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def save_members(self, members):
        with open(self.FILE, "w", encoding="utf-8") as file:
            json.dump(members, file, indent=4)

    def generate_member_id(self):
        members = self.load_members()
        numbers = [
            int(member["member_id"][1:])
            for member in members
            if isinstance(member.get("member_id"), str)
            and member["member_id"].startswith("M")
            and member["member_id"][1:].isdigit()
        ]
        return f"M{max(numbers, default=0) + 1:03d}"

    def add_member(self, name, phone, plan):
        if not name.strip() or not phone.strip():
            raise ValueError("Name and phone are required.")

        members = self.load_members()
        member_id = self.generate_member_id()
        member = Member(name.strip(), phone.strip(), member_id, plan)
        members.append(member.to_dict())
        self.save_members(members)
        return member_id

    def view_members(self):
        return self.load_members()

    def search_member(self, member_id):
        for member in self.load_members():
            if member.get("member_id") == member_id:
                return member
        return None

    def update_member(self, member_id, name, phone, plan):
        if not name.strip() or not phone.strip():
            return False

        members = self.load_members()
        for member in members:
            if member.get("member_id") == member_id:
                member["name"] = name.strip()
                member["phone"] = phone.strip()
                member["plan"] = plan
                self.save_members(members)
                return True
        return False

    def delete_member(self, member_id):
        members = self.load_members()
        updated_members = [
            member for member in members
            if member.get("member_id") != member_id
        ]

        if len(updated_members) == len(members):
            return False

        self.save_members(updated_members)
        return True


# =====================================
# BASIC TEST
# Run: python member_management.py
# =====================================

if __name__ == "__main__":
    manager = MemberManagement()
    print("Gym Management System - Member Module")
    print("Current members:", manager.view_members())
    print("To add a member, use manager.add_member(name, phone, plan).")
