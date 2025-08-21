""" #Model in Verilog for a full adder and addfunctionality to perform logical operations of XOR, XNOR, 
AND and OR gates. Write test bench with appropriate input patterns to verify the modeled behaviour. """

class fa_g:

    def __init__(self, a, b, cin):
        self.a = a
        self.b = b
        self.cin = cin
        self.s = None
        self.cout = None
        self.evaluate()

    def evaluate(self):
        self.s = self.a ^ self.b ^ self.cin
        x = self.a & self.b
        y = self.b & self.cin
        z = self.a & self.cin
        self.cout = x | y | z

    def get_outputs(self):
        return (self.s, self.cout)

class fa_b:

    def __init__(self, a, b, cin):
        self.a = a
        self.b = b
        self.cin = cin
        self.s = None
        self.cout = None
        self.evaluate()

    def evaluate(self):
        input_val = self.a << 2 | self.b << 1 | self.cin
        if input_val == 0:
            (self.s, self.cout) = (0, 0)
        elif input_val in [1, 2, 4]:
            (self.s, self.cout) = (1, 0)
        elif input_val in [3, 5, 6]:
            (self.s, self.cout) = (0, 1)
        elif input_val == 7:
            (self.s, self.cout) = (1, 1)
        else:
            (self.s, self.cout) = (None, None)

    def get_outputs(self):
        return (self.s, self.cout)

class ha:

    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.s = None
        self.c = None
        self.evaluate()

    def evaluate(self):
        self.s = self.a ^ self.b
        self.c = self.a & self.b

    def get_outputs(self):
        return (self.s, self.c)

class fa_h:

    def __init__(self, a, b, cin):
        self.a = a
        self.b = b
        self.cin = cin
        self.s = None
        self.cout = None
        self.evaluate()

    def evaluate(self):
        ha1 = ha(self.a, self.b)
        (s1, c1) = ha1.get_outputs()
        ha2 = ha(s1, self.cin)
        (self.s, c2) = ha2.get_outputs()
        self.cout = c1 | c2

    def get_outputs(self):
        return (self.s, self.cout)

def test_full_adders():
    test_cases = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)]
    print('Testing all full adder implementations:')
    print('a b cin | Gate | Behavioral | Half-Adder')
    print('----------------------------------------')
    for (a, b, cin) in test_cases:
        fa_gate = fa_g(a, b, cin)
        (s_g, cout_g) = fa_gate.get_outputs()
        fa_behav = fa_b(a, b, cin)
        (s_b, cout_b) = fa_behav.get_outputs()
        fa_ha = fa_h(a, b, cin)
        (s_h, cout_h) = fa_ha.get_outputs()
        print(f'{a} {b} {cin}  | {s_g}{cout_g}   | {s_b}{cout_b}        | {s_h}{cout_h}')

if __name__ == '__main__':
    test_full_adders()
    print('\nExample usage:')
    (a, b, cin) = (1, 1, 1)
    adder = fa_g(a, b, cin)
    (s, cout) = adder.get_outputs()
    print(f'{a} + {b} + {cin} = {cout}{s} (carry, sum)')
