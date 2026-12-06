class Invoice:
    def mark(self):
        self.sent = True

print("sent" in Invoice.__static_attributes__, Invoice.__firstlineno__ > 0)
