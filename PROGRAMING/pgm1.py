#8 to 3 encoder with priority and without priority

class Encoder:
    @staticmethod
    def encoder_without_or(a):
        """
        First encoder implementation using OR logic
        """
        y = [0, 0, 0]
        y[2] = a[7] or a[6] or a[5] or a[4]
        y[1] = a[7] or a[6] or a[3] or a[2]
        y[0] = a[7] or a[5] or a[3] or a[1]
        return y

    @staticmethod
    def encoder_without_en(a):
        """
        Encoder without enable signal
        """
        y = [0, 0, 0]
        y[2] = bool(a[7] or a[6] or a[5] or a[4])
        y[1] = bool(a[7] or a[6] or a[3] or a[2])
        y[0] = bool(a[7] or a[5] or a[3] or a[1])
        return y

    @staticmethod
    def encoder_with_en(a, en):
        """
        Encoder with enable signal using case-like logic
        """
        if not en:
            return [1, 1, 1]  # High impedance equivalent

        if a[7] == 1:
            return [1, 1, 1]
        elif a[6] == 1:
            return [1, 1, 0]
        elif a[5] == 1:
            return [1, 0, 1]
        elif a[4] == 1:
            return [1, 0, 0]
        elif a[3] == 1:
            return [0, 1, 1]
        elif a[2] == 1:
            return [0, 1, 0]
        elif a[1] == 1:
            return [0, 0, 1]
        elif a[0] == 1:
            return [0, 0, 0]
        else:
            return [1, 1, 1]  # x state equivalent

    @staticmethod
    def encoder_with_casex(a, en):
        """
        Encoder with casex-like logic
        """
        if not en:
            return [1, 1, 1]  # High impedance equivalent

        if a[7] == 1:
            return [1, 1, 1]
        elif a[6] == 1:
            return [1, 1, 0]
        elif a[5] == 1:
            return [1, 0, 1]
        elif a[4] == 1:
            return [1, 0, 0]
        elif a[3] == 1:
            return [0, 1, 1]
        elif a[2] == 1:
            return [0, 1, 0]
        elif a[1] == 1:
            return [0, 0, 1]
        elif a[0] == 1:
            return [0, 0, 0]
        else:
            return [1, 1, 1]  # x state equivalent

# Example usage
def main():
    # Test input
    a = [0, 0, 0, 0, 0, 0, 1, 0]  # Binary representation
    en = True

    print("OR Logic Encoder:", Encoder.encoder_without_or(a))
    print("Without Enable Encoder:", Encoder.encoder_without_en(a))
    print("With Enable Encoder:", Encoder.encoder_with_en(a, en))
    print("CaseX Encoder:", Encoder.encoder_with_casex(a, en))

if __name__ == "__main__":
    main()
