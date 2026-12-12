package core;

/**
 * Strategy interface for outputting log messages to different destinations.
 */
public interface LogAppender {
    void append(LogMessage message);
    void setLevel(LogLevel level);
    LogLevel getLevel();
    boolean isEnabled(LogLevel level);
    void setFormatter(LogFormatter formatter);
    LogFormatter getFormatter();
}
