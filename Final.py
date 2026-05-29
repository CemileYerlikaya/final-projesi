class TuringMachine:
    def __init__(self, plaka):
        self.tape = list(plaka) + ['B'] 
        self.head = 0
        self.state = 'q0'  
        self.halted = False
        self.result = "RED"

    def step(self):
        char = self.tape[self.head]
        print(f"Durum: {self.state}, Okunan: {char}, Bant: {''.join(self.tape)}")

        if self.state == 'q0':
            if char.isdigit(): 
                self.transition('q1', 'R')
            else: self.halt()

        elif self.state == 'q1':
            if char.isdigit(): 
                self.transition('q2', 'R')
            else: self.halt()

        elif self.state == 'q2':
            if char.isalpha() and char.isupper(): 
                self.transition('q3', 'R')
            else: self.halt()

        elif self.state == 'q3':
            if char.isalpha() and char.isupper(): 
                self.transition('q4', 'R')
            else: self.halt()

        elif self.state == 'q4':
            if char.isdigit(): 
                self.transition('q5', 'R')
            else: self.halt()

        elif self.state == 'q5':
            if char.isdigit():
                self.transition('q6', 'R')
            else: self.halt()

        elif self.state == 'q6':
            if char.isdigit(): 
                self.transition('q7', 'R')
            else: self.halt()

        elif self.state == 'q7':
            if char == 'B':
                self.result = "KABUL"
            self.halt()

    def transition(self, next_state, direction):
        self.state = next_state
        if direction == 'R':
            self.head += 1
        elif direction == 'L':
            self.head -= 1

    def halt(self):
        self.halted = True

    def run(self):
        print("\n--- Turing Makinesi Çalışıyor ---")
        while not self.halted:
            self.step()
        print(f"--- SONUÇ: {self.result} ---\n")
        return self.result

if __name__ == "__main__":
    print("Araç Plaka Formatı Tanıyıcı (NNLLNNN)")
    print("Örnek Geçerli Format: 55AB123")
    
    while True:
        kullanici_girdisi = input("Kontrol edilecek plakayı girin (Çıkış için 'q'): ")
        if kullanici_girdisi.lower() == 'q':
            break
            
        tm = TuringMachine(kullanici_girdisi)
        tm.run()