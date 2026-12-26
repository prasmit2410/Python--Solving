class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        line = []
        line_length = 0  # total characters of words currently in line

        for word in words:
            # Check if adding this word + required minimum spaces (len(line)) exceeds maxWidth
            if line_length + len(line) + len(word) > maxWidth:
                spaces_needed = maxWidth - line_length
                gaps = len(line) - 1

                if gaps == 0:
                    # Single-word line: left-justify and pad trailing spaces
                    result.append(line[0] + " " * spaces_needed)
                else:
                    base_space, extra_space = divmod(spaces_needed, gaps)
                    justified = []
                    for i in range(gaps):
                        justified.append(line[i])
                        # Leftmost 'extra_space' slots get 1 extra space
                        justified.append(" " * (base_space + (1 if i < extra_space else 0)))
                    justified.append(line[-1])
                    result.append("".join(justified))

                # Reset for the new line
                line = []
                line_length = 0

            line.append(word)
            line_length += len(word)

        # Last line: left-justify with single spaces between words and trailing padding
        last_line = " ".join(line)
        result.append(last_line + " " * (maxWidth - len(last_line)))

        return result

        