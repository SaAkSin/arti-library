class Base { slot = () => 12; }
class Board extends Base { total() { return super.slot(); } }
