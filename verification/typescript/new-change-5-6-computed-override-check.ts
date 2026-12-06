const prepare = Symbol("준비");
const shutDown = Symbol("마감");
class Base { [prepare]() {} }
class Depot extends Base { override [shutDown]() {} }
