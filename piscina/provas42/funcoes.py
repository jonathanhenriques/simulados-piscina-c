from .base import ALLOC, WRITE, Prova

prova = Prova("Exam")
LIST_HEADER = """
#ifndef FT_LIST_H
#define FT_LIST_H
typedef struct s_list
{
    struct s_list *next;
    void *data;
} t_list;
#endif
"""
INT_LIST = ("list.h", """
#ifndef LIST_H
#define LIST_H
typedef struct s_list
{
    int data;
    struct s_list *next;
} t_list;
#endif
""")
ARRAY = """
int tab[32];
for (int i=1;i<argc;i++) tab[i-1]=atoi(argv[i]);
"""
LINKS = """
t_list nodes[32];
for (int i=1;i<argc;i++)
{
    nodes[i-1].data=argv[i];
    nodes[i-1].next=i+1<argc ? &nodes[i] : NULL;
}
t_list *head=argc>1 ? nodes : NULL;
"""

prova.f("max", "medium", "vetores",
        "Retorne o máximo dos len elementos de tab ou 0 quando len for zero.",
        "Return the largest of the len elements of tab, or zero when len is zero.",
        "int @(int *tab, unsigned int len)", ARRAY+'printf("%d",@(tab,argc-1));',
        [(("-5","-8","-1"),"-1"), ((),"0"), (("3","3","2"),"3")],
        """
        unsigned int i = 1;
        int best;

        if (!len)
            return 0;
        best = tab[0];
        while (i < len)
        {
            if (tab[i] > best)
                best = tab[i];
            i++;
        }
        return best;
        """)

prova.f("sort_int_tab", "medium", "vetores",
        "Ordene size inteiros em ordem crescente no mesmo vetor e preserve duplicatas.",
        "Sort size integers in ascending order in place and preserve duplicates.",
        "void @(int *tab, unsigned int size)", ARRAY+'@(tab,argc-1); for (int i=1;i<argc;i++) printf("%d ",tab[i-1]);',
        [(("3","-1","3","2"),"-1 2 3 3 "), ((),"")],
        """
        unsigned int i;
        int temp;

        while (size > 1)
        {
            i = 0;
            while (i + 1 < size)
            {
                if (tab[i] > tab[i + 1])
                {
                    temp = tab[i];
                    tab[i] = tab[i + 1];
                    tab[i + 1] = temp;
                }
                i++;
            }
            size--;
        }
        """)

prova.f("ft_list_size", "medium", "listas",
        "Conte os nós da lista ligada. A lista vazia tem tamanho 0.",
        "Count the nodes in the linked list. An empty list has length zero.",
        "int @(t_list *begin_list)", LINKS+'printf("%d",@(head));',
        [(("a","b","c"),"3"), (("a",),"1"), ((),"0")],
        "int count = 0;\nwhile (begin_list)\n{\n    count++;\n    begin_list = begin_list->next;\n}\nreturn count;",
        arquivos={"ft_list.h":LIST_HEADER}, includes='"ft_list.h"')

prova.f("ft_list_foreach", "hard", "listas callbacks",
        "Aplique f ao dado de cada nó em ordem. Entregue ft_list.h com next e data, nessa ordem.",
        "Apply f to each node's data in order. Submit ft_list.h with next and data in that order.",
        "void @(t_list *begin_list, void (*f)(void *))", LINKS+"@(head,show);",
        [(("a","b"),"a|b|"), ((),"")],
        "while (begin_list)\n{\n    f(begin_list->data);\n    begin_list = begin_list->next;\n}",
        arquivos={"ft_list.h":LIST_HEADER}, includes='"ft_list.h"',
        preludio='static void show(void *data) { printf("%s|",(char *)data); }')

prova.f("ft_list_remove_if", "hard", "listas callbacks",
        "Remova e libere cada nó cujo dado compare igual à referência. Preserve a ordem e atualize a cabeça quando necessário.",
        "Remove and free each node whose data compares equal to the reference. Preserve order and update the head as needed.",
        "void @(t_list **begin_list, void *data_ref, int (*cmp)())",
        '''
        t_list *head=NULL;
        for (int i=argc-1;i>1;i--) {
            t_list *p=malloc(sizeof(*p));
            *p=(t_list){head,argv[i]};
            head=p;
        }
        @(&head,argv[1],compare);
        while (head) { t_list *p=head; printf("%s|",(char *)p->data); head=p->next; free(p); }
        ''',
        [(("a","a","b","a","c"),"b|c|"), (("x","a","b"),"a|b|"), (("x",),"")],
        """
        t_list *current;
        int (*compare_data)(void *,void *) = (int (*)(void *,void *))cmp;

        while (*begin_list)
        {
            current = *begin_list;
            if (compare_data(current->data,data_ref) == 0)
            {
                *begin_list = current->next;
                free(current);
            }
            else
                begin_list = &current->next;
        }
        """, anexo=("ft_list.h",LIST_HEADER), includes="<stdlib.h>", permitidas=("free",),
        preludio="static int compare(void *a,void *b) { return strcmp(a,b); }")

prova.f("sort_list", "hard", "listas callbacks",
        "Ordene a lista segundo cmp e retorne sua cabeça. cmp retorna valor não nulo quando os dois dados já estão na ordem correta. Preserve duplicatas.",
        "Sort the list using cmp and return its head. cmp is nonzero when two values are in order. Keep duplicates.",
        "t_list *@(t_list *lst, int (*cmp)(int, int))",
        '''
        t_list nodes[32];
        for (int i=2;i<argc;i++)
            nodes[i-2]=(t_list){atoi(argv[i]),i+1<argc ? &nodes[i-1] : NULL};
        t_list *p=@(argc>2 ? nodes : NULL, argv[1][0]=='a' ? up : down);
        while (p) { printf("%d ",p->data); p=p->next; }
        ''',
        [(("a","3","1","3","2"),"1 2 3 3 "), (("d","3","1","3","2"),"3 3 2 1 "), (("a",),"")],
        """
        t_list *current;
        int swapped = 1;
        int value;

        while (swapped)
        {
            swapped = 0;
            current = lst;
            while (current && current->next)
            {
                if (current->data != current->next->data && !cmp(current->data,current->next->data))
                {
                    value = current->data;
                    current->data = current->next->data;
                    current->next->data = value;
                    swapped = 1;
                }
                current = current->next;
            }
        }
        return lst;
        """, anexo=INT_LIST,
        preludio="static int up(int a,int b) { return a<=b; }\nstatic int down(int a,int b) { return a>=b; }")

prova.f("cycle_detector", "hard", "listas",
        "Retorne 1 se algum nó da lista puder ser visitado duas vezes ao seguir next, ou 0 caso contrário.",
        "Return 1 if following next can visit a node twice, or zero otherwise.",
        "int @(const t_list *list)",
        '''
        t_list nodes[4] = {{1,&nodes[1]},{2,&nodes[2]},{3,&nodes[3]},{4,NULL}};
        int cycle=atoi(argv[1]);
        if (cycle>=0) nodes[3].next=&nodes[cycle];
        printf("%d",@(argc>2 ? NULL : nodes));
        ''',
        [(("-1",),"0"), (("0",),"1"), (("2",),"1"), (("-1","empty"),"0")],
        """
        const t_list *slow = list;
        const t_list *fast = list;
        while (fast && fast->next)
        {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast)
                return 1;
        }
        return 0;
        """, anexo=INT_LIST, permitidas=("malloc","free"))

prova.f("flood_fill", "hard", "vetores recursao",
        "A partir de begin, substitua por F a região de caracteres iguais conectados pelos quatro vizinhos. size dá a largura x e a altura y. As coordenadas começam em zero.",
        "Starting at begin, replace the four-connected region of equal characters with F. size gives width x and height y. Coordinates are zero-based.",
        "void @(char **tab, t_point size, t_point begin)",
        '''
        t_point begin={atoi(argv[1]),atoi(argv[2])};
        t_point size={(int)strlen(argv[3]),argc-3};
        @(argv+3,size,begin);
        for (int i=3;i<argc;i++) puts(argv[i]);
        ''',
        [(("0","0","AA.","A.A","..A"),"FF.\nF.A\n..A\n"), (("2","0","AA.","A.A"),"AAF\nA.A\n"),
         (("0","0","FF"),"FF\n")],
        """
        if (begin.x < 0 || begin.y < 0 || begin.x >= size.x || begin.y >= size.y)
            return;
        if (tab[begin.y][begin.x] != 'F')
            fill(tab,size,begin.x,begin.y,tab[begin.y][begin.x]);
        """, auxiliares="""
        static void fill(char **tab,t_point size,int x,int y,char old)
        {
            if (x < 0 || y < 0 || x >= size.x || y >= size.y || tab[y][x] != old)
                return;
            tab[y][x] = 'F';
            fill(tab,size,x+1,y,old);
            fill(tab,size,x-1,y,old);
            fill(tab,size,x,y+1,old);
            fill(tab,size,x,y-1,old);
        }
        """, anexo=("t_point.h", """#ifndef T_POINT_H
#define T_POINT_H
typedef struct s_point { int x; int y; } t_point;
#endif
"""))

prova.f("moment", "hard", "malloc conversao",
        "Aloque um texto em inglês com a maior unidade inteira aplicável a duration segundos. Use mês de 30 dias, plural conforme a contagem, e o formato 1 minute ago. ou 2 minutes ago.",
        "Allocate an English string using the largest whole unit applicable to duration seconds. Use 30-day months, singular or plural, and a format such as 1 minute ago. or 2 minutes ago.",
        "char *@(unsigned int duration)", 'char *r=@(strtoul(argv[1],NULL,10)); if (!r) return 1; puts(r); free(r);',
        [(("0",),"0 seconds ago.\n"), (("1",),"1 second ago.\n"), (("65",),"1 minute ago.\n"),
         (("120",),"2 minutes ago.\n"), (("3735",),"1 hour ago.\n"), (("2592000",),"1 month ago.\n"), (("86400",),"1 day ago.\n")],
        """
        unsigned int units[] = {2592000,86400,3600,60,1};
        const char *names[] = {"month","day","hour","minute","second"};
        unsigned int i = 0;
        char *result = malloc(32);
        char *end;

        if (!result)
            return NULL;
        while (i < 4 && duration < units[i])
            i++;
        duration /= units[i];
        end = write_digits(result,duration);
        end = copy(end," ");
        end = copy(end,names[i]);
        if (duration != 1)
            end = copy(end,"s");
        copy(end," ago.");
        return result;
        """, includes="<stdlib.h>", permitidas=("malloc","free"),
        auxiliares="""
        static char *copy(char *out,const char *text)
        {
            while (*text)
                *out++ = *text++;
            *out = 0;
            return out;
        }

        static char *write_digits(char *out,unsigned int n)
        {
            unsigned int divisor = 1;
            while (n / divisor >= 10)
                divisor *= 10;
            while (divisor)
            {
                *out++ = '0' + (n / divisor) % 10;
                divisor /= 10;
            }
            return out;
        }
        """)

prova.f("ft_itoa_base", "hard", "malloc conversao",
        "Aloque a representação de value em uma base de 2 a 16, com letras maiúsculas. Só na base 10 preserve o sinal. Nas demais, interprete value como unsigned int.",
        "Allocate the representation of value in a base from 2 to 16, using uppercase letters. Use a sign only in base ten. In other bases treat the value as unsigned int.",
        "char *@(int value, int base)",
        'char *r=@(atoi(argv[1]),atoi(argv[2])); if (!r) return 1; printf("%s",r); free(r);',
        [(("42","16"),"2A"), (("-3","10"),"-3"), (("-1","16"),"FFFFFFFF"), (("0","2"),"0")],
        """
        const char *digits = "0123456789ABCDEF";
        unsigned int number = value;
        int sign = base == 10 && value < 0;
        unsigned int divisor = 1;
        int length = sign + 1;
        int i = 0;
        char *result;

        if (base < 2 || base > 16)
            return NULL;
        if (sign)
            number = -(long long)value;
        while (number / divisor >= (unsigned int)base)
        {
            divisor *= base;
            length++;
        }
        result = malloc(length + 1);
        if (!result)
            return NULL;
        if (sign)
            result[i++] = '-';
        while (divisor)
        {
            result[i++] = digits[(number / divisor) % base];
            divisor /= base;
        }
        result[i] = 0;
        return result;
        """, **ALLOC)
