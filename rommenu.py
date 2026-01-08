class Menu:
    def __init__(self, title="Menu"):
        self.title = title
        self.options = []

    def add_option(self, text, action):
        """
        Menüye yeni seçenek ekler
        text   : Menüde görünen yazı
        action : Seçildiğinde çalışacak fonksiyon
        """
        self.options.append((text, action))

    def show(self):
        print("\n" + self.title)
        print("-" * len(self.title))
        for i, (text, _) in enumerate(self.options, start=1):
            print(f"{i}) {text}")

    def run(self):
        while True:
            self.show()
            try:
                choice = int(input("\nSeçiminiz: "))
                if 1 <= choice <= len(self.options):
                    self.options[choice - 1][1]()
                else:
                    print("Geçersiz seçim, tekrar deneyin.")
            except ValueError:
                print("Lütfen bir sayı giriniz.")
