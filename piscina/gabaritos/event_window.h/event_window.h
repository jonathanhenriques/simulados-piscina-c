#ifndef EVENT_WINDOW_H
# define EVENT_WINDOW_H

enum e_window_kind
{
	WINDOW_REST = -1,
	WINDOW_WORK = 2,
	WINDOW_CHECK = 5
};

struct s_event_window
{
	unsigned int		inicio;
	unsigned int		duracao;
	enum e_window_kind	tipo;
};

#endif
