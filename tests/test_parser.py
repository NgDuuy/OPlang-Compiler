from utils import Parser


def test_001():
    """Test basic class with main method"""
    source = """class Program { static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_002():
    """Test method with parameters"""
    source = """class Math { int add(int a; int b) { return a + b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_003():
    """Test class with attribute declaration"""
    source = """class Test { int x; static void main() { x := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_004():
    """Test class with string attribute"""
    source = """class Test { string name; static void main() { name := "Alice"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_005():
    """Test final attribute declaration"""
    source = """class Constants { final float PI = 3.14159; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_006():
    """Test if-else statement"""
    source = """class Test { 
        static void main() { 
            if (x > 0) then { 
                io.writeStrLn("positive"); 
            } else { 
                io.writeStrLn("negative"); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_007():
    """Test for loop with to keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 1 to 10 do { 
                i := i + 1; 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_008():
    """Test for loop with downto keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 10 downto 1 do { 
                io.writeInt(i); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_009():
    """Test array declaration and access"""
    source = """class Test { 
        static void main() { 
            int[3] arr = {1, 2, 3};
            int first;
            first := arr[0];
            arr[1] := 42;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_010():
    """Test string concatenation and object creation"""
    source = """class Test { 
        static void main() { 
            string result;
            result := "Hello" ^ " " ^ "World";
            Test obj;
            obj := new Test();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_011():
    """Test parser error: missing closing brace in class declaration"""
    source = """class Test { int x = 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 24: <EOF>"
    assert Parser(source).parse() == expected
def test_012():
    """Test nested if-else statements"""
    source = """class Test {
        static void main() {
            if (x == 0) then {
                if (y > 0) then {
                    io.writeStrLn("nested");
                } else {
                    io.writeStrLn("else");
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_013():
    """Test for loop with nested loops"""
    source = """class Loop {
        static void main() {
            int i; int j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i + j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_014():
    """Test nested for loops"""
    source = """class Loop {
        static void main() {
            int i, j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i * j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_015():
    """Test break and continue"""
    source = """class Loop {
        static void main() {
            for i := 1 to 10 do {
                if (i == 5) then break;
                if (i == 2) then continue;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_016():
    """Test method with return type and parameters"""
    source = """class Calc {
        int square(int x) {
            return x * x;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_017():
    """Test class inheritance"""
    source = """class Child extends Parent {
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_018():
    """Test constructor"""
    source = """class Person {
        string name;
        Person(string n) {
            name := n;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_019():
    """Test multiple classes"""
    source = """class A { int x; }
    class B { static void main() { A a; a := new A(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_020():
    """Test nested blocks"""
    source = """class Test {
        static void main() {
            {
                int x;
                {
                    int y;
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_021():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_022():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_023():
    """Test method overloading"""
    source = """class Math {
        int add(int a; int b) { return a + b; }
        float add(float x; float y) { return x + y; }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_024():
    """Test array of strings"""
    source = """class Test {
        static void main() {
            string[2] names = {"Alice", "Bob"};
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_025():
    """Test object method call"""
    source = """class A {
        void hello() { io.writeStr("hi"); }
    }
    class B {
        static void main() {
            A a;
            a := new A();
            a.hello();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


# ----- ERROR TEST CASES -----

def test_026():
    """Test parser error: missing semicolon"""
    source = """class Test { static void main() { int x } }"""
    expected = "Error on line 1 col 40: }"
    assert Parser(source).parse() == expected

def test_027():
    """Test parser error: wrong keyword"""
    source = """clas Test { static void main() {} }"""
    expected = "Error on line 1 col 0: clas"
    assert Parser(source).parse() == expected


def test_028():
    """Test parser error: unclosed string"""
    source = """class Test { static void main() { string s = "hello; } }"""
    expected = "Unclosed String: hello; } }"
    assert Parser(source).parse() == expected


def test_029():
    """Test parser error: unexpected token"""
    source = """class Test { int 123x; static void main() {} }"""
    expected = "Error on line 1 col 17: 123"
    assert Parser(source).parse() == expected

def test_030():
    """Test parser error: extra closing brace"""
    source = """class Test { static void main() {} }}"""
    expected = "Error on line 1 col 36: }"
    assert Parser(source).parse() == expected

def test_031():
    """Test basic class with main method"""
    source = """class Program { static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_032():
    """Test method with parameters"""
    source = """class Math { int add(int a; int b) { return a + b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_033():
    """Test class with attribute declaration"""
    source = """class Test { int x; static void main() { x := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_034():
    """Test class with string attribute"""
    source = """class Test { string name; static void main() { name := "Alice"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_035():
    """Test final attribute declaration"""
    source = """class Constants { final float PI = 3.14159; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_036():
    """Test if-else statement"""
    source = """class Test { 
        static void main() { 
            if (x > 0) then { 
                io.writeStrLn("positive"); 
            } else { 
                io.writeStrLn("negative"); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_037():
    """Test for loop with to keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 1 to 10 do { 
                i := i + 1; 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_038():
    """Test for loop with downto keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 10 downto 1 do { 
                io.writeInt(i); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_039():
    """Test array declaration and access"""
    source = """class Test { 
        static void main() { 
            int[3] arr = {1, 2, 3};
            int first;
            first := arr[0];
            arr[1] := 42;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_040():
    """Test string concatenation and object creation"""
    source = """class Test { 
        static void main() { 
            string result;
            result := "Hello" ^ " " ^ "World";
            Test obj;
            obj := new Test();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_041():
    """Test parser error: missing closing brace in class declaration"""
    source = """class Test { int x = 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 24: <EOF>"
    assert Parser(source).parse() == expected
def test_042():
    """Test nested if-else statements"""
    source = """class Test {
        static void main() {
            if (x == 0) then {
                if (y > 0) then {
                    io.writeStrLn("nested");
                } else {
                    io.writeStrLn("else");
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_043():
    """Test for loop with nested loops"""
    source = """class Loop {
        static void main() {
            int i; int j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i + j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_044():
    """Test nested for loops"""
    source = """class Loop {
        static void main() {
            int i, j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i * j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_045():
    """Test break and continue"""
    source = """class Loop {
        static void main() {
            for i := 1 to 10 do {
                if (i == 5) then break;
                if (i == 2) then continue;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_046():
    """Test method with return type and parameters"""
    source = """class Calc {
        int square(int x) {
            return x * x;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_047():
    """Test class inheritance"""
    source = """class Child extends Parent {
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_048():
    """Test constructor"""
    source = """class Person {
        string name;
        Person(string n) {
            name := n;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_049():
    """Test multiple classes"""
    source = """class A { int x; }
    class B { static void main() { A a; a := new A(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_050():
    """Test nested blocks"""
    source = """class Test {
        static void main() {
            {
                int x;
                {
                    int y;
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_051():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_052():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_053():
    """Test method overloading"""
    source = """class Math {
        int add(int a; int b) { return a + b; }
        float add(float x; float y) { return x + y; }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_054():
    """Test array of strings"""
    source = """class Test {
        static void main() {
            string[2] names = {"Alice", "Bob"};
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_055():
    """Test object method call"""
    source = """class A {
        void hello() { io.writeStr("hi"); }
    }
    class B {
        static void main() {
            A a;
            a := new A();
            a.hello();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


# ----- ERROR TEST CASES -----

def test_066():
    """Test parser error: missing semicolon"""
    source = """class Test { static void main() { int x } }"""
    expected = "Error on line 1 col 40: }"
    assert Parser(source).parse() == expected

def test_067():
    """Test parser error: wrong keyword"""
    source = """clas Test { static void main() {} }"""
    expected = "Error on line 1 col 0: clas"
    assert Parser(source).parse() == expected


def test_068():
    """Test parser error: unclosed string"""
    source = """class Test { static void main() { string s = "hello; } }"""
    expected = "Unclosed String: hello; } }"
    assert Parser(source).parse() == expected


def test_069():
    """Test parser error: unexpected token"""
    source = """class Test { int 123x; static void main() {} }"""
    expected = "Error on line 1 col 17: 123"
    assert Parser(source).parse() == expected

def test_070():
    """Test parser error: extra closing brace"""
    source = """class Test { static void main() {} }}"""
    expected = "Error on line 1 col 36: }"
    assert Parser(source).parse() == expected

def test_071():
    """Test parser error: missing closing brace in class declaration"""
    source = """class Test { int x = 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 24: <EOF>"
    assert Parser(source).parse() == expected
def test_072():
    """Test nested if-else statements"""
    source = """class Test {
        static void main() {
            if (x == 0) then {
                if (y > 0) then {
                    io.writeStrLn("nested");
                } else {
                    io.writeStrLn("else");
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_073():
    """Test for loop with nested loops"""
    source = """class Loop {
        static void main() {
            int i; int j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i + j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_074():
    """Test nested for loops"""
    source = """class Loop {
        static void main() {
            int i, j;
            for i := 1 to 3 do {
                for j := 1 to 2 do {
                    io.writeInt(i * j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_075():
    """Test break and continue"""
    source = """class Loop {
        static void main() {
            for i := 1 to 10 do {
                if (i == 5) then break;
                if (i == 2) then continue;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_076():
    """Test method with return type and parameters"""
    source = """class Calc {
        int square(int x) {
            return x * x;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_077():
    """Test class inheritance"""
    source = """class Child extends Parent {
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_078():
    """Test constructor"""
    source = """class Person {
        string name;
        Person(string n) {
            name := n;
        }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_079():
    """Test multiple classes"""
    source = """class A { int x; }
    class B { static void main() { A a; a := new A(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_080():
    """Test nested blocks"""
    source = """class Test {
        static void main() {
            {
                int x;
                {
                    int y;
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_081():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_082():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_083():
    """Test method overloading"""
    source = """class Math {
        int add(int a; int b) { return a + b; }
        float add(float x; float y) { return x + y; }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_084():
    """Test array of strings"""
    source = """class Test {
        static void main() {
            string[2] names = {"Alice", "Bob"};
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_085():
    """Test object method call"""
    source = """class A {
        void hello() { io.writeStr("hi"); }
    }
    class B {
        static void main() {
            A a;
            a := new A();
            a.hello();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


# ----- ERROR TEST CASES -----

def test_086():
    """Test parser error: missing semicolon"""
    source = """class Test { static void main() { int x } }"""
    expected = "Error on line 1 col 40: }"
    assert Parser(source).parse() == expected

def test_087():
    """Test parser error: wrong keyword"""
    source = """clas Test { static void main() {} }"""
    expected = "Error on line 1 col 0: clas"
    assert Parser(source).parse() == expected


def test_088():
    """Test parser error: unclosed string"""
    source = """class Test { static void main() { string s = "hello; } }"""
    expected = "Unclosed String: hello; } }"
    assert Parser(source).parse() == expected


def test_089():
    """Test parser error: unexpected token"""
    source = """class Test { int 123x; static void main() {} }"""
    expected = "Error on line 1 col 17: 123"
    assert Parser(source).parse() == expected

def test_090():
    """Test parser error: extra closing brace"""
    source = """class Test { static void main() {} }}"""
    expected = "Error on line 1 col 36: }"
    assert Parser(source).parse() == expected
def test_091():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_092():
    """Test attribute with initialization"""
    source = """class Test {
        int x = 100;
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_093():
    """Test method overloading"""
    source = """class Math {
        int add(int a; int b) { return a + b; }
        float add(float x; float y) { return x + y; }
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_094():
    """Test array of strings"""
    source = """class Test {
        static void main() {
            string[2] names = {"Alice", "Bob"};
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_095():
    """Test object method call"""
    source = """class A {
        void hello() { io.writeStr("hi"); }
    }
    class B {
        static void main() {
            A a;
            a := new A();
            a.hello();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


# ----- ERROR TEST CASES -----

def test_096():
    """Test parser error: missing semicolon"""
    source = """class Test { static void main() { int x } }"""
    expected = "Error on line 1 col 40: }"
    assert Parser(source).parse() == expected

def test_097():
    """Test parser error: wrong keyword"""
    source = """clas Test { static void main() {} }"""
    expected = "Error on line 1 col 0: clas"
    assert Parser(source).parse() == expected


def test_098():
    """Test parser error: unclosed string"""
    source = """class Test { static void main() { string s = "hello; } }"""
    expected = "Unclosed String: hello; } }"
    assert Parser(source).parse() == expected


def test_099():
    """Test parser error: unexpected token"""
    source = """class Test { int 123x; static void main() {} }"""
    expected = "Error on line 1 col 17: 123"
    assert Parser(source).parse() == expected

def test_0100():
    """Test parser error: extra closing brace"""
    source = """class Test { static void main() {} }}"""
    expected = "Error on line 1 col 36: }"
    assert Parser(source).parse() == expected