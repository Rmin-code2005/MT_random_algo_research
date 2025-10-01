class random:
    def __init__(self, seed):
        self._w = 32
        self._seed_len = 624
        self._midel_of_seed_len = 397
        self._r = 31
        self._a = 0x9908B0DF
        self._b = 0x9D2C5680
        self._c = 0xEFC60000
        self._alpha = 1812433253
        self._lower_mask = (1 << self._r) - 1
        self._upper_mask = (~self._lower_mask) & 0xFFFFFFFF
        self._state = [0] * self._seed_len
        self._state[0] = seed
        for i in range(1, self._seed_len):
            self._state[i] = (self._alpha * (self._state[i - 1] ^ (self._state[i - 1] >> 30)) + i) & 0xFFFFFFFF

    def twist(self):
        for i in range(self._seed_len):
            x = (self._state[i] & self._upper_mask) + (self._state[(i + 1) % self._seed_len] & self._lower_mask)
            xa = x >> 1
            if x % 2 != 0:
                xa ^= self._a
            self._state[i] = self._state[(i + self._midel_of_seed_len) % self._seed_len] ^ xa

    def get_random_num(self, count , min=None , max=None):
        output = []
        for i in range(count % self._midel_of_seed_len):
            y = self._state[i]
            y ^= (y >> 11)
            y ^= (y << 7) & self._b
            y ^= (y << 15) & self._c
            y ^= (y >> 18)
            output.append(y & 0xFFFFFFFF)
        if((min != None ) ^ (max !=None)):
            raise "Eror in min and max (both of them should be set!!!)"
        elif( (min!=None )and (max!=None)):
            output = [int(min+(i/4294967295) *(max-min)) for i in output]
        return output

random_number_generator = random(1)
random_number_generator.twist()
print(random_number_generator.get_random_num(6,100,200))