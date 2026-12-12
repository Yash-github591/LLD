package appenders;

import core.LogAppender;
import core.LogFormatter;
import core.LogLevel;
import core.LogMessage;
import formatters.SimpleFormatter;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;

/**
 * Appender that writes formatted log messages to a file.
 */
public class FileAppender implements LogAppender {
    private LogLevel level;
    private LogFormatter formatter;
    private final String filePath;
    private PrintWriter writer;

    public FileAppender(String filePath) {
        this(filePath, LogLevel.DEBUG);
    }

    public FileAppender(String filePath, LogLevel level) {
        this.filePath = filePath;
        this.level = level;
        this.formatter = new SimpleFormatter();
        initializeWriter();
    }

    private void initializeWriter() {
        try {
            this.writer = new PrintWriter(new FileWriter(filePath, true), true);
        } catch (IOException e) {
            System.err.println("Failed to initialize FileAppender for " + filePath + ": " + e.getMessage());
        }
    }

    @Override
    public synchronized void append(LogMessage message) {
        if (!isEnabled(message.getLevel())) return;
        String formatted = formatter.format(message);
        if (writer != null) {
            writer.println(formatted);
        } else {
            // Graceful degradation: fallback to console
            System.err.println("[FileFallback] " + formatted);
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
}
