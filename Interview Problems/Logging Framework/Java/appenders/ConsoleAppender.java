package appenders;

import core.LogAppender;
import core.LogFormatter;
import core.LogLevel;
import core.LogMessage;
import formatters.SimpleFormatter;
import java.io.PrintStream;

/**
 * Appender that writes formatted log messages to the console (System.out / System.err).
 */
public class ConsoleAppender implements LogAppender {
    private LogLevel level;
    private LogFormatter formatter;
    private PrintStream outputStream;

    public ConsoleAppender() {
        this(LogLevel.DEBUG);
    }

    public ConsoleAppender(LogLevel level) {
        this.level = level;
        this.formatter = new SimpleFormatter();
        this.outputStream = null; // null = auto-route ERROR/FATAL to System.err
    }

    @Override
    public void append(LogMessage message) {
        if (!isEnabled(message.getLevel())) return;
        String formatted = formatter.format(message);
        if (outputStream != null) {
            outputStream.println(formatted);
        } else if (message.getLevel().isGreaterOrEqual(LogLevel.ERROR)) {
            System.err.println(formatted);
        } else {
            System.out.println(formatted);
        }
    }

    @Override
    public void setLevel(LogLevel level) { this.level = level; }

    @Override
    public LogLevel getLevel() { return level; }

    @Override
    public boolean isEnabled(LogLevel level) { return level.isGreaterOrEqual(this.level); }

    @Override
    public void setFormatter(LogFormatter formatter) { this.formatter = formatter; }

    @Override
    public LogFormatter getFormatter() { return formatter; }

    public void setOutputStream(PrintStream outputStream) { this.outputStream = outputStream; }
}
