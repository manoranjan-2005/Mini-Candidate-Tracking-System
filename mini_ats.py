# 1. OOPs Implementation: Parent Class
class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

# 2. Inheritance: Candidate inherits from Person
class Candidate(Person):
    def __init__(self, name, email, skills, status="Applied"):
        super().__init__(name, email)
        self.skills = [s.strip().lower() for s in skills.split(",")]
        self.status = status  # Applied, Interviewing, Offered, Rejected

    def __str__(self):
        return f"Name: {self.name} | Email: {self.email} | Skills: {', '.join(self.skills)} | Status: {self.status}"

# 3. Core System Logic using Data Structures
class CandidateTrackingSystem:
    def __init__(self):
        # Dictionary (HashMap) for O(1) fast lookup by email
        self.candidate_db = {}
        # List to maintain chronological order of submissions
        self.candidate_list = []

    def add_candidate(self, name, email, skills):
        if email in self.candidate_db:
            print("\n❌ Error: Candidate with this email already exists!")
            return
        
        new_candidate = Candidate(name, email, skills)
        self.candidate_db[email] = new_candidate
        self.candidate_list.append(new_candidate)
        print(f"\n✅ Candidate {name} added successfully!")

    def display_all(self):
        if not self.candidate_list:
            print("\n📁 No candidates registered yet.")
            return
        print("\n--- ALL CANDIDATES ---")
        for candidate in self.candidate_list:
            print(candidate)

    def filter_by_skill(self, skill):
        target_skill = skill.strip().lower()
        # Filtering using list tracking
        results = [c for c in self.candidate_list if target_skill in c.skills]
        
        if not results:
            print(f"\n🔍 No candidates found with the skill: {skill}")
            return
        print(f"\n--- CANDIDATES WITH SKILL: {skill} ---")
        for c in results:
            print(c)

# 4. Command-Line Interface (CLI) Loop
def main():
    ats = CandidateTrackingSystem()
    print("=============================================")
    print("  WELCOME TO MINI CANDIDATE TRACKING SYSTEM  ")
    print("=============================================")

    while True:
        print("\n1. Add Candidate")
        print("2. View All Candidates")
        print("3. Filter Candidates by Skill")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            skills = input("Enter Skills (comma-separated, e.g., Python, Java, SQL): ")
            ats.add_candidate(name, email, skills)
        elif choice == "2":
            ats.display_all()
        elif choice == "3":
            skill = input("Enter Skill to search: ")
            ats.filter_by_skill(skill)
        elif choice == "4":
            print("\nThank you for using Mini ATS. Exiting...")
            break
        else:
            print("\n❌ Invalid choice! Please select between 1 and 4.")

if __name__ == "__main__":
    main()