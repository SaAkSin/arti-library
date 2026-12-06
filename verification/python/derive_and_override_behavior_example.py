class Label:
    def heading(self):
        return "수납"

    def caption(self):
        return "일반"


class PriorityLabel(Label):
    def caption(self):
        return super().caption() + " / 우선"


label = PriorityLabel()
print(label.heading(), label.caption())
