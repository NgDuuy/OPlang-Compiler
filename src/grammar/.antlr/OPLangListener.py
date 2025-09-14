# Generated from c:/University/Ki251_KHMT/PPL/Source/oplang-compiler/src/grammar/OPLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .OPLangParser import OPLangParser
else:
    from OPLangParser import OPLangParser

# This class defines a complete listener for a parse tree produced by OPLangParser.
class OPLangListener(ParseTreeListener):

    # Enter a parse tree produced by OPLangParser#program.
    def enterProgram(self, ctx:OPLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by OPLangParser#program.
    def exitProgram(self, ctx:OPLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by OPLangParser#classdecl.
    def enterClassdecl(self, ctx:OPLangParser.ClassdeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#classdecl.
    def exitClassdecl(self, ctx:OPLangParser.ClassdeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#member.
    def enterMember(self, ctx:OPLangParser.MemberContext):
        pass

    # Exit a parse tree produced by OPLangParser#member.
    def exitMember(self, ctx:OPLangParser.MemberContext):
        pass


    # Enter a parse tree produced by OPLangParser#attrdecl.
    def enterAttrdecl(self, ctx:OPLangParser.AttrdeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#attrdecl.
    def exitAttrdecl(self, ctx:OPLangParser.AttrdeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#attrlist.
    def enterAttrlist(self, ctx:OPLangParser.AttrlistContext):
        pass

    # Exit a parse tree produced by OPLangParser#attrlist.
    def exitAttrlist(self, ctx:OPLangParser.AttrlistContext):
        pass


    # Enter a parse tree produced by OPLangParser#attritem.
    def enterAttritem(self, ctx:OPLangParser.AttritemContext):
        pass

    # Exit a parse tree produced by OPLangParser#attritem.
    def exitAttritem(self, ctx:OPLangParser.AttritemContext):
        pass


    # Enter a parse tree produced by OPLangParser#methoddecl.
    def enterMethoddecl(self, ctx:OPLangParser.MethoddeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#methoddecl.
    def exitMethoddecl(self, ctx:OPLangParser.MethoddeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#mainmethod.
    def enterMainmethod(self, ctx:OPLangParser.MainmethodContext):
        pass

    # Exit a parse tree produced by OPLangParser#mainmethod.
    def exitMainmethod(self, ctx:OPLangParser.MainmethodContext):
        pass


    # Enter a parse tree produced by OPLangParser#constructordecl.
    def enterConstructordecl(self, ctx:OPLangParser.ConstructordeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#constructordecl.
    def exitConstructordecl(self, ctx:OPLangParser.ConstructordeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#destructordecl.
    def enterDestructordecl(self, ctx:OPLangParser.DestructordeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#destructordecl.
    def exitDestructordecl(self, ctx:OPLangParser.DestructordeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#type.
    def enterType(self, ctx:OPLangParser.TypeContext):
        pass

    # Exit a parse tree produced by OPLangParser#type.
    def exitType(self, ctx:OPLangParser.TypeContext):
        pass


    # Enter a parse tree produced by OPLangParser#paramlist.
    def enterParamlist(self, ctx:OPLangParser.ParamlistContext):
        pass

    # Exit a parse tree produced by OPLangParser#paramlist.
    def exitParamlist(self, ctx:OPLangParser.ParamlistContext):
        pass


    # Enter a parse tree produced by OPLangParser#param.
    def enterParam(self, ctx:OPLangParser.ParamContext):
        pass

    # Exit a parse tree produced by OPLangParser#param.
    def exitParam(self, ctx:OPLangParser.ParamContext):
        pass


    # Enter a parse tree produced by OPLangParser#blockstmt.
    def enterBlockstmt(self, ctx:OPLangParser.BlockstmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#blockstmt.
    def exitBlockstmt(self, ctx:OPLangParser.BlockstmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#stmt.
    def enterStmt(self, ctx:OPLangParser.StmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#stmt.
    def exitStmt(self, ctx:OPLangParser.StmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#expr.
    def enterExpr(self, ctx:OPLangParser.ExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#expr.
    def exitExpr(self, ctx:OPLangParser.ExprContext):
        pass



del OPLangParser