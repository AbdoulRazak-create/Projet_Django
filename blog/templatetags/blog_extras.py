from django import template

from random import randint

register=template.Library()
@register.filter
def citation(texte):
    return "<< %s >> " % texte

@register.filter

def smartTruncat(texte,nb):
    try:
        nb=int(nb)
    except ValueError:
        return texte
    if(len(texte)<=nb):
        return texte
    texte1=texte[0:nb]
    if(texte1[nb-1]!=' '):
        i=nb
        while(texte[i]!=' ' and i<len(texte)):
            texte1+=texte[i]
            i+=1
    
    texte1+="..."
    return texte1

@register.tag
def random(parser,token):
    try:
        nom_tag,begin,end=token.split_contents()
    except ValueError:
        msg="le tag %s doit contenir exactement deux arguments" % token.split_contents()[0]
        raise template.TemplateSyntaxError(msg)
    try:
        begin,end=int(begin),int(end)
    except ValueError:
        msg="Les arguments du tag %s sont obligatoirement des entiers" % nom_tag
        raise template.TemplateSyntaxError(msg)
    if begin>end:
        msg='L\'argument "begin" doit forcement etre inferieur a l\'argument "end" dans le tag %s' % nom_tag
        raise template.TemplateSyntaxError(msg)
    
    return RandomNode(begin,end)

class RandomNode(template.Node):
    def __init__(self,begin,end):
        self.begin=begin
        self.end=end
    def render(self,context):
        return str(randint(self.begin,self.end))



