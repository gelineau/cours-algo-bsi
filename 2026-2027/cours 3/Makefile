MD      := cours3.md
HTML    := cours3.html
PDF     := cours3.pdf
CHROME  := google-chrome

.PHONY: build_pdf clean

build_pdf: $(PDF)
	rm -f $(HTML)

$(HTML): $(MD)
	pandoc "$<" -s -o $(HTML) --metadata title="Cours 3 - Exercices"

$(PDF): $(HTML)
	$(CHROME) --headless --disable-gpu --no-pdf-header-footer \
		--print-to-pdf=$(PDF) "file://$(CURDIR)/$(HTML)"

clean:
	rm -f $(HTML) $(PDF)
