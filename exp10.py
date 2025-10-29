from experta import *


class CaseDetails(Fact):
    pass


class LegalConsultationExpertSystem(KnowledgeEngine):

    @Rule(CaseDetails(issue='rent_increase', notice_given='no'))
    def illegal_rent_increase(self):
        print("\nAdvice: Rent increase without notice is illegal.")

    @Rule(CaseDetails(issue='eviction', notice_given='yes', notice_period=P(lambda x: x < 30)))
    def insufficient_eviction_notice(self):
        print("\nAdvice: Eviction notice period too short.")

    @Rule(CaseDetails(issue='eviction', notice_given='yes', notice_period=P(lambda x: x >= 30)))
    def valid_eviction_notice(self):
        print("\nAdvice: Eviction notice period valid.")

    @Rule(CaseDetails(issue='security_deposit', landlord_withheld=True, reason='no_damage'))
    def wrongful_security_deposit_withhold(self):
        print("\nAdvice: Deposit withheld wrongly; consider complaint.")

    @Rule(CaseDetails(issue='lease_termination', tenant_left='early', lease_terms='fixed'))
    def early_lease_termination(self):
        print("\nAdvice: Early lease termination may incur penalties.")

    @Rule(CaseDetails(issue='unknown'))
    def default_advice(self):
        print("\nAdvice: Consult a legal professional.")


def main():
    engine = LegalConsultationExpertSystem()
    engine.reset()

    print("=== Legal Consultation Expert System ===")
    print("Select your legal issue:")
    print("1. Rent Increase")
    print("2. Eviction Notice")
    print("3. Security Deposit")
    print("4. Lease Termination")
    print("5. Other")

    choice = input("Enter choice (1-5): ").strip()

    if choice == '1':
        notice = input("Notice given before rent increase? (yes/no): ").strip().lower()
        engine.declare(CaseDetails(issue='rent_increase', notice_given=notice))

    elif choice == '2':
        notice = input("Eviction notice given? (yes/no): ").strip().lower()
        if notice == 'yes':
            try:
                days = int(input("Days notice given?: ").strip())
            except ValueError:
                days = 0
            engine.declare(CaseDetails(issue='eviction', notice_given='yes', notice_period=days))
        else:
            engine.declare(CaseDetails(issue='eviction', notice_given='no', notice_period=0))

    elif choice == '3':
        withheld = input("Security deposit withheld? (yes/no): ").strip().lower()
        if withheld == 'yes':
            reason = input("Damage to property? (yes/no): ").strip().lower()
            reason_val = 'no_damage' if reason == 'no' else 'damage'
            engine.declare(CaseDetails(issue='security_deposit', landlord_withheld=True, reason=reason_val))
        else:
            engine.declare(CaseDetails(issue='security_deposit', landlord_withheld=False))

    elif choice == '4':
        tenant_left = input("Tenant left early? (yes/no): ").strip().lower()
        lease_terms = input("Lease type? (fixed/month-to-month): ").strip().lower()
        engine.declare(CaseDetails(issue='lease_termination', tenant_left=tenant_left, lease_terms=lease_terms))

    else:
        engine.declare(CaseDetails(issue='unknown'))

    print("\nProcessing your case...")
    engine.run()
    print("\nThank you for using the Legal Consultation Expert System.")


if __name__ == "__main__":
    main()
