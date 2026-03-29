# ============================================================
#  WEEK 11 LAB — Q2: PASSWORD STRENGTH CHECKER
#  COMP2152 — Hayden Markusich
# ============================================================
#
#  For the term project, you'll be looking for weak passwords
#  on 0x10.cloud. This class helps you understand what makes
#  a password weak or strong.
#
# ============================================================


class PasswordChecker:
    def __init__(self):
        self.common_passwords = ["admin", "password", "123456", "root"]
        self.history = []

    def check_common(self, password):
        return password.lower() in self.common_passwords

    def check_strength(self, password):
        has_length = len(password) >= 8
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*" for c in password)

        return {
            "length": has_length,
            "digit": has_digit,
            "special": has_special
        }

    def evaluate(self, password):
        if self.check_common(password):
            result = "WEAK (common password)"
        else:
            checks = self.check_strength(password)
            score = sum(checks.values())

            if score <= 1:
                result = "WEAK"
            elif score == 2:
                result = "MEDIUM"
            else:
                result = "STRONG"

        self.history.append((password, result))
        return result


if __name__ == "__main__":
    checker = PasswordChecker()

    passwords = ["admin", "hello", "hello123", "Hello@123"]

    for pwd in passwords:
        result = checker.evaluate(pwd)
        print(f"{pwd}: {result}")