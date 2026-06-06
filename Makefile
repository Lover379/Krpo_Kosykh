PHONY: create-practice remove-practice

create-practice:
	mkdir -p $(NAME)
	cp MakePracticefile $(NAME)/Makefile

remove-practice:
	rm -rf $(NAME)