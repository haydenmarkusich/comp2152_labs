# ============================================================
#  WEEK 11 LAB — Q3: VULNERABILITY REPORT
#  COMP2152 — Hayden Markusich
# ============================================================
#
#  For the term project, each team member finds a vulnerability
#  and writes a report. This class represents those findings
#  and organizes them into a team report.
#
# ============================================================


class Finding:
    def __init__(self, title, severity):
        self.title = title
        self.severity = severity

    def __str__(self):
        return f"{self.title} [{self.severity}]"


class Report:
    def __init__(self, team_name):
        self.team_name = team_name
        self.findings = []

    def add_finding(self, finding):
        self.findings.append(finding)

    def get_by_severity(self, severity):
        return [f for f in self.findings if f.severity == severity]

    def summary(self):
        print(f"Team: {self.team_name}")
        print(f"Total findings: {len(self.findings)}")

        high = len([f for f in self.findings if f.severity == "HIGH"])
        medium = len([f for f in self.findings if f.severity == "MEDIUM"])
        low = len([f for f in self.findings if f.severity == "LOW"])

        print(f"HIGH:   {high}")
        print(f"MEDIUM: {medium}")
        print(f"LOW:    {low}")
        print("----------------------------------------")

        for f in self.findings:
            print(f)


if __name__ == "__main__":
    report = Report("Security Team")

    report.add_finding(Finding("Open SSH Port", "HIGH"))
    report.add_finding(Finding("Weak Password", "MEDIUM"))
    report.add_finding(Finding("Outdated Software", "LOW"))

    report.summary()