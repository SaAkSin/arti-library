const post = Symbol("전송");
class ConsoleBase { [post]() {} }
class ConsoleNext extends ConsoleBase { [post]() {} }
