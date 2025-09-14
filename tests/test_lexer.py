from utils import Tokenizer


def test_001():
    """Test basic identifier tokenization"""
    source = "abc"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_002():
    """Test keywords recognition"""
    source = "class extends static final if else for do then to downto new this void boolean int float string true false nil break continue return"
    expected = "class,extends,static,final,if,else,for,do,then,to,downto,new,this,void,boolean,int,float,string,true,false,nil,break,continue,return,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_003():
    """Test integer literals"""
    source = "42 0 255 2500"
    expected = "42,0,255,2500,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_004():
    """Test float literals"""
    source = "9.0 12e8 1. 0.33E-3 128e+42"
    expected = "9.0,12e8,1.,0.33E-3,128e+42,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_005():
    """Test boolean literals"""
    source = "true false"
    expected = "true,false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_006():
    """Test unclosed string literal error"""
    source = '"Hello World'
    expected = "Unclosed String: Hello World"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_007():
    """Test illegal escape sequence error"""
    source = '"Hello \\x World"'
    expected = "Illegal Escape In String: Hello \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_008():
    """Test error character (non-ASCII or invalid character)"""
    source = "int x := 5; @ invalid"
    expected = "int,x,:=,5,;,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009():
    """Test valid string literals with escape sequences"""
    source = '"This is a string containing tab \\t" "He asked me: \\"Where is John?\\""'
    expected = "This is a string containing tab \\t,He asked me: \\\"Where is John?\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009a():
    """Test string literals return content without quotes"""
    source = '"Hello World"'
    expected = "Hello World,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009b():
    """Test empty string literal"""
    source = '""'
    expected = ",EOF"  # Empty string content
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_010():
    """Test operators and separators"""
    source = "+ - * / \\ % == != < <= > >= && || ! := ^ new . ( ) [ ] { } , ; :"
    expected = "+,-,*,/,\\,%,==,!=,<,<=,>,>=,&&,||,!,:=,^,new,.,(,),[,],{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_011():
    """Test identifier with underscore and digits"""
    source = "var_1 another_var var123"
    expected = "var_1,another_var,var123,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_012():
    """Test keyword vs identifier confusion"""
    source = "intx floaty className"
    expected = "intx,floaty,className,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_013():
    """Test leading zeros in integers"""
    source = "000 0123"
    expected = "000,0123,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_014():
    """Test negative integers and floats"""
    source = "-42 -3.14 -5e10"
    expected = "-,42,-,3.14,-,5e10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_015():
    """Test floats without integer part"""
    source = ".5 .123E+2"
    expected = ".5,.123E+2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_016():
    """Test floats without fractional part"""
    source = "42. 99E3"
    expected = "42.,99E3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_017():
    """Test float with both exponent and fractional"""
    source = "3.1415e+10"
    expected = "3.1415e+10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_018():
    """Test simple string literal"""
    source = '"abc"'
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_019():
    """Test string with escaped quotes"""
    source = '"He said: \\"Hi\\""'
    expected = "He said: \\\"Hi\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_020():
    """Test string with newline escape"""
    source = '"Line1\\nLine2"'
    expected = "Line1\\nLine2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_021():
    """Test unclosed string with escape"""
    source = '"Hello\\nWorld'
    expected = "Unclosed String: Hello\\nWorld"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_022():
    """Test illegal escape with backslash and digit"""
    source = '"123\\9abc"'
    expected = "Illegal Escape In String: 123\\9"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_023():
    """Test empty string with space inside"""
    source = '" "'
    expected = " ,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_024():
    """Test multiple operators sequence with comment"""
    source = "+++ -- ** # this is a comment"
    expected = "+,+,+,-,-,*,*,EOF"  
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_025():
    """Test separators only"""
    source = "(){},;:"
    expected = "(,),{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_026():
    """Test mixed operators with assignment"""
    source = "a := b + c * d"
    expected = "a,:=,b,+,c,*,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_027():
    """Test comment starting with #"""
    source = "hello #world"
    expected = "hello,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_028():
    """Test error token with unicode"""
    source = "π = 3.14"
    expected = "Error Token π"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_029():
    """Test error token with emoji"""
    source = "smile 🙂"
    expected = "smile,Error Token 🙂"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_030():
    """Test combination: identifier, number, string, operator"""
    source = "x := 42; y := \"hi\";"
    expected = "x,:=,42,;,y,:=,hi,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_031():
    """Test single-line comment with #"""
    source = "abc # this is comment"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_032():
    """Test block comment"""
    source = "a /* inside comment */ b"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_033():
    """Test block comment spanning multiple lines"""
    source = """a /* first line
    second line
    third line */ c"""
    expected = "a,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_034():
    """Test unterminated block comment - now treated as normal tokens"""
    source = "a /* unterminated"
    result = Tokenizer(source).get_tokens_as_string()
    # Kết quả mong muốn là token bình thường + EOF
    assert result == "a,/,*,unterminated,EOF"

def test_035():
    """Test floating point with exponent only"""
    source = "1e10 2E-5"
    expected = "1e10,2E-5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_036():
    """Test escaped newline inside string"""
    source = '"Hello\\nWorld"'
    expected = "Hello\\nWorld,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_037():
    """Test multiple semicolons and commas"""
    source = "x;; y,, z"
    expected = "x,;,;,y,,,,,z,EOF" 
    assert Tokenizer(source).get_tokens_as_string() == expected



def test_038():
    """Test operator precedence sequence"""
    source = "a+b*c-d/e"
    expected = "a,+,b,*,c,-,d,/,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_039():
    """Test string concatenation operator ^"""
    source = '"a" ^ "b"'
    expected = "a,^,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_040():
    """Test nil literal"""
    source = "nil"
    expected = "nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_041():
    """Test boolean operators"""
    source = "true && false || true"
    expected = "true,&&,false,||,true,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_042():
    """Test nested new object creation"""
    source = "new Test(new A())"
    expected = "new,Test,(,new,A,(,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_043():
    """Test array literal initialization"""
    source = "{1,2,3,4}"
    expected = "{,1,,,2,,,3,,,4,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_044():
    """Test return, break, continue keywords"""
    source = "return break continue"
    expected = "return,break,continue,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_045():
    """Test complex expression with mix of operators"""
    source = "(x+1)^2 >= y && z != nil"
    expected = "(,x,+,1,),^,2,>=,y,&&,z,!=,nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_046():
    """Test string with newline escape"""
    source = '"Line1\\nLine2"'
    expected = "Line1\\nLine2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_047():
    """Test unclosed string with escape"""
    source = '"Hello\\nWorld'
    expected = "Unclosed String: Hello\\nWorld"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_048():
    """Test illegal escape with backslash and digit"""
    source = '"123\\9abc"'
    expected = "Illegal Escape In String: 123\\9"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_049():
    """Test empty string with space inside"""
    source = '" "'
    expected = " ,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_050():
    """Test multiple operators sequence with comment"""
    source = "+++ -- ** # this is a comment"
    expected = "+,+,+,-,-,*,*,EOF"  
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_051():
    """Test separators only"""
    source = "(){},;:"
    expected = "(,),{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_052():
    """Test mixed operators with assignment"""
    source = "a := b + c * d"
    expected = "a,:=,b,+,c,*,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_053():
    """Test comment starting with #"""
    source = "hello #world"
    expected = "hello,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_054():
    """Test error token with unicode"""
    source = "π = 3.14"
    expected = "Error Token π"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_055():
    """Test error token with emoji"""
    source = "smile 🙂"
    expected = "smile,Error Token 🙂"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_056():
    """Test combination: identifier, number, string, operator"""
    source = "x := 42; y := \"hi\";"
    expected = "x,:=,42,;,y,:=,hi,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_057():
    """Test single-line comment with #"""
    source = "abc # this is comment"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_058():
    """Test block comment"""
    source = "a /* inside comment */ b"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_059():
    """Test block comment spanning multiple lines"""
    source = """a /* first line
    second line
    third line */ c"""
    expected = "a,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_060():
    """Test unterminated block comment - now treated as normal tokens"""
    source = "a /* unterminated"
    result = Tokenizer(source).get_tokens_as_string()
    # Kết quả mong muốn là token bình thường + EOF
    assert result == "a,/,*,unterminated,EOF"

def test_061():
    """Test floating point with exponent only"""
    source = "1e10 2E-5"
    expected = "1e10,2E-5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_062():
    """Test escaped newline inside string"""
    source = '"Hello\\nWorld"'
    expected = "Hello\\nWorld,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_063():
    """Test multiple semicolons and commas"""
    source = "x;; y,, z"
    expected = "x,;,;,y,,,,,z,EOF" 
    assert Tokenizer(source).get_tokens_as_string() == expected



def test_064():
    """Test operator precedence sequence"""
    source = "a+b*c-d/e"
    expected = "a,+,b,*,c,-,d,/,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_065():
    """Test string concatenation operator ^"""
    source = '"a" ^ "b"'
    expected = "a,^,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_066():
    """Test nil literal"""
    source = "nil"
    expected = "nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_067():
    """Test boolean operators"""
    source = "true && false || true"
    expected = "true,&&,false,||,true,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_068():
    """Test nested new object creation"""
    source = "new Test(new A())"
    expected = "new,Test,(,new,A,(,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_069():
    """Test array literal initialization"""
    source = "{1,2,3,4}"
    expected = "{,1,,,2,,,3,,,4,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_070():
    """Test return, break, continue keywords"""
    source = "return break continue"
    expected = "return,break,continue,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_071():
    """Test complex expression with mix of operators"""
    source = "(x+1)^2 >= y && z != nil"
    expected = "(,x,+,1,),^,2,>=,y,&&,z,!=,nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_072():
    """Test nested new object creation"""
    source = "new Test(new A())"
    expected = "new,Test,(,new,A,(,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_073():
    """Test array literal initialization"""
    source = "{1,2,3,4}"
    expected = "{,1,,,2,,,3,,,4,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_074():
    """Test return, break, continue keywords"""
    source = "return break continue"
    expected = "return,break,continue,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_075():
    """Test complex expression with mix of operators"""
    source = "(x+1)^2 >= y && z != nil"
    expected = "(,x,+,1,),^,2,>=,y,&&,z,!=,nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_076():
    """Test string with newline escape"""
    source = '"Line1\\nLine2"'
    expected = "Line1\\nLine2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_077():
    """Test unclosed string with escape"""
    source = '"Hello\\nWorld'
    expected = "Unclosed String: Hello\\nWorld"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_078():
    """Test illegal escape with backslash and digit"""
    source = '"123\\9abc"'
    expected = "Illegal Escape In String: 123\\9"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_079():
    """Test empty string with space inside"""
    source = '" "'
    expected = " ,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_080():
    """Test multiple operators sequence with comment"""
    source = "+++ -- ** # this is a comment"
    expected = "+,+,+,-,-,*,*,EOF"  
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_081():
    """Test separators only"""
    source = "(){},;:"
    expected = "(,),{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_082():
    """Test mixed operators with assignment"""
    source = "a := b + c * d"
    expected = "a,:=,b,+,c,*,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_083():
    """Test comment starting with #"""
    source = "hello #world"
    expected = "hello,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_084():
    """Test error token with unicode"""
    source = "π = 3.14"
    expected = "Error Token π"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_085():
    """Test error token with emoji"""
    source = "smile 🙂"
    expected = "smile,Error Token 🙂"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_086():
    """Test combination: identifier, number, string, operator"""
    source = "x := 42; y := \"hi\";"
    expected = "x,:=,42,;,y,:=,hi,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_087():
    """Test single-line comment with #"""
    source = "abc # this is comment"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_088():
    """Test block comment"""
    source = "a /* inside comment */ b"
    expected = "a,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_089():
    """Test block comment spanning multiple lines"""
    source = """a /* first line
    second line
    third line */ c"""
    expected = "a,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_090():
    """Test unterminated block comment - now treated as normal tokens"""
    source = "a /* unterminated"
    result = Tokenizer(source).get_tokens_as_string()
    # Kết quả mong muốn là token bình thường + EOF
    assert result == "a,/,*,unterminated,EOF"

def test_091():
    """Test floating point with exponent only"""
    source = "1e10 2E-5"
    expected = "1e10,2E-5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_092():
    """Test escaped newline inside string"""
    source = '"Hello\\nWorld"'
    expected = "Hello\\nWorld,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_093():
    """Test multiple semicolons and commas"""
    source = "x;; y,, z"
    expected = "x,;,;,y,,,,,z,EOF" 
    assert Tokenizer(source).get_tokens_as_string() == expected



def test_094():
    """Test operator precedence sequence"""
    source = "a+b*c-d/e"
    expected = "a,+,b,*,c,-,d,/,e,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_095():
    """Test string concatenation operator ^"""
    source = '"a" ^ "b"'
    expected = "a,^,b,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_096():
    """Test nil literal"""
    source = "nil"
    expected = "nil,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_097():
    """Test boolean operators"""
    source = "true && false || true"
    expected = "true,&&,false,||,true,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_098():
    """Test nested new object creation"""
    source = "new Test(new A())"
    expected = "new,Test,(,new,A,(,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

