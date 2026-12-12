package formatters;

import core.LogFormatter;
import core.LogMessage;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;

/**
 * Formats log messages using a configurable pattern.
 * Default: "[%LEVEL] %TIMESTAMP - %MESSAGE"
 */
public class SimpleFormatter implements LogFormatter {
    private String pattern;
    private String dateFormat;
    private DateTimeFormatter dateTimeFormatter;

    public SimpleFormatter() {
        this("[%LEVEL] %TIMESTAMP - %MESSAGE");
    }

    public SimpleFormatter(String pattern) {
        this.pattern = (pattern != null && !pattern.isEmpty()) ? pattern : "[%LEVEL] %TIMESTAMP - %MESSAGE";
        setDateFormat("yyyy-MM-dd HH:mm:ss");
    }

    @Override
    public String format(LogMessage message) {
        String formattedTime = dateTimeFormatter.format(message.getTimestamp());
        return pattern
            .replace("%LEVEL", message.getLevel().toString())
            .replace("%TIMESTAMP", formattedTime)
            .replace("%MESSAGE", message.getMessage());
    }

    @Override
    public void setPattern(String pattern) {
        if (pattern != null && !pattern.isEmpty()) this.pattern = pattern;
    }

    @Override
    public String getPattern() { return pattern; }

    @Override
    public void setDateFormat(String dateFormat) {
        try {
            this.dateFormat = dateFormat;
            this.dateTimeFormatter = DateTimeFormatter.ofPattern(dateFormat).withZone(ZoneId.systemDefault());
        } catch (IllegalArgumentException e) {
            this.dateFormat = "yyyy-MM-dd HH:mm:ss";
            this.dateTimeFormatter = DateTimeFormatter.ofPattern(this.dateFormat).withZone(ZoneId.systemDefault());
        }
    }
}
