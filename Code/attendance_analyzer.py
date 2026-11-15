
import pandas as pd
import matplotlib.pyplot as plt

# Minimum attendance required
MIN_ATTENDANCE = 75

# ----------------------------------
# STEP 1: Load attendance CSV file
# ----------------------------------

def load_data():
    try:
        df = pd.read_csv("attendance.csv")

        # Check required columns
        required_columns = [
            "Name",
            "Subject",
            "Classes_Held",
            "Classes_Attended"
        ]

        for column in required_columns:
            if column not in df.columns:
                print("Error: Missing column:", column)
                return None

        # Convert attendance columns into numbers
        df["Classes_Held"] = pd.to_numeric(
            df["Classes_Held"], errors="coerce"
        )

        df["Classes_Attended"] = pd.to_numeric(
            df["Classes_Attended"], errors="coerce"
        )

        # Remove invalid records
        valid = (
            df["Name"].notna()
            & df["Subject"].notna()
            & df["Classes_Held"].notna()
            & df["Classes_Attended"].notna()
            & (df["Classes_Held"] > 0)
            & (df["Classes_Attended"] >= 0)
            & (df["Classes_Attended"] <= df["Classes_Held"])
        )

        invalid_count = len(df) - valid.sum()

        if invalid_count > 0:
            print(
                invalid_count,
                "invalid record(s) skipped."
            )

        df = df[valid].copy()

        # Remove unnecessary spaces
        df["Name"] = df["Name"].astype(str).str.strip()
        df["Subject"] = df["Subject"].astype(str).str.strip()

        # Remove blank names and subjects
        df = df[
            (df["Name"] != "")
            & (df["Subject"] != "")
        ].copy()

        # Calculate attendance percentage
        df["Percentage"] = (
            df["Classes_Attended"]
            / df["Classes_Held"]
        ) * 100

        return df

    except FileNotFoundError:
        print("Error: attendance.csv file not found!")
        return None

    except Exception as e:
        print("Error loading file:", e)
        return None


# ----------------------------------
# STEP 2: Display attendance percentage
# ----------------------------------

def show_percentage(df):

    print("\n----- STUDENT ATTENDANCE PERCENTAGE -----")

    if df.empty:
        print("No valid attendance records found.")
        return

    for _, row in df.iterrows():

        print(
            f"{row['Name']} | "
            f"{row['Subject']} | "
            f"{row['Percentage']:.2f}%"
        )

        if row["Percentage"] >= MIN_ATTENDANCE:
            print("Status: Eligible")
        else:
            print("Status: Not Eligible")

        print("--------------------------------")


# ----------------------------------
# STEP 3: Find students below 75%
# ----------------------------------

def show_shortage(df):

    print("\n----- ATTENDANCE SHORTAGE LIST -----")

    if df.empty:
        print("No valid attendance records found.")
        return

    shortage = df[df["Percentage"] < MIN_ATTENDANCE]

    if shortage.empty:
        print("No student below 75%.")

        for _, row in df.iterrows():
            print(
                f"{row['Name']} "
                f"({row['Percentage']:.2f}%) is eligible."
            )

    else:
        for _, row in shortage.iterrows():

            print(
                f"Name: {row['Name']}"
            )

            print(
                f"Subject: {row['Subject']}"
            )

            print(
                f"Attendance: {row['Percentage']:.2f}%"
            )

            print("Status: Attendance Shortage")
            print("--------------------------------")


# ----------------------------------
# STEP 4: Subject-wise average
# ----------------------------------

def subject_average(df):

    print("\n----- SUBJECT-WISE AVERAGE ATTENDANCE -----")

    if df.empty:
        print("No valid attendance records found.")
        return

    average = df.groupby("Subject")["Percentage"].mean()

    print(average.round(2))

    # Display bar chart
    plt.figure(figsize=(8, 5))

    average.plot(
        kind="bar",
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Subject-wise Average Attendance ")

    plt.xlabel("Subjects")

    plt.ylabel("Average Attendance (%)")

    plt.axhline(
        y=MIN_ATTENDANCE,
        color="red",
        linestyle="--",
        label="Minimum Required (75%)"
    )

    plt.legend()

    plt.xticks(rotation=0)

    plt.tight_layout()

    plt.show()



# ----------------------------------
# STEP 5: Eligibility Pie Chart
# ----------------------------------

def eligibility_pie_chart(df):

    print("\n----- ELIGIBILITY PIE CHART -----")

    if df.empty:
        print("No valid attendance records found.")
        return

    # Count eligible and not eligible records
    eligible = (df["Percentage"] >= MIN_ATTENDANCE).sum()
    not_eligible = (df["Percentage"] < MIN_ATTENDANCE).sum()

    if eligible + not_eligible == 0:
        print("No attendance data available.")
        return

    labels = ["Eligible", "Not Eligible"]
    values = [eligible, not_eligible]

    colors = ["lightgreen", "lightcoral"]

    plt.figure(figsize=(7, 7))

    plt.pie(
        values,
        labels=labels,
        colors=colors,
        autopct="%1.1f%%",
        startangle=90,
        explode=(0.05, 0.05),
        shadow=True
    )

    plt.title("Student Eligibility Based on Attendance")

    plt.axis("equal")

    plt.show()


# ----------------------------------
# STEP 6: Main menu
# ----------------------------------

def main():

    df = load_data()

    if df is None:
        return

    if df.empty:
        print("No valid attendance data available.")
        return

    while True:

        print("\n================================")
        print("     COLLEGE ATTENDANCE ANALYZER")
        print("================================")

        print("1. Calculate Attendance Percentage")
        print("2. Show Attendance Shortage List")
        print("3. Subject-wise Average Attendance and Bar Chart")
        print("4. Eligibility Pie Chart")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":

            show_percentage(df)

        elif choice == "2":

            show_shortage(df)

        elif choice == "3":

            subject_average(df)

        elif choice == "4":

            eligibility_pie_chart(df)

        elif choice == "5":

            print("\nThank you for using College Attendance Analyzer!")
            break

        else:

            print("Invalid choice! Please enter 1, 2, 3, 4 or 5.")



# ----------------------------------
# PROGRAM EXECUTION
# ----------------------------------

if __name__ == "__main__":
    main()
