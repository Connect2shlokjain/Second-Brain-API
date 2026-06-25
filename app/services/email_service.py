class EmailService:
    @staticmethod
    def generate_email(purpose: str, tone: str) -> str:
        """
        Generate a simple email based on purpose and tone.
        """

        greetings = {
            "Professional": "Dear Sir/Madam,",
            "Formal": "Respected Sir/Madam,",
            "Friendly": "Hi,",
            "Casual": "Hello,"
        }

        closings = {
            "Professional": "Kind regards,",
            "Formal": "Sincerely,",
            "Friendly": "Best regards,",
            "Casual": "Thanks,"
        }

        greeting = greetings.get(tone, "Hello,")
        closing = closings.get(tone, "Regards,")

        email = f"""{greeting}

I hope you are doing well.

I am writing regarding {purpose}. I would appreciate your time and consideration regarding this matter.

Please let me know if any further information is required.

{closing}
Second Brain User
"""

        return email