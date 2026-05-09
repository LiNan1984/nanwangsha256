package com.ccmgw.util;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
/**
 * API 签名工具：与 ApiKeyAuthFilter 约定一致，供调用方生成 X-Signature。
 * 签名字符串：Method + \n + RequestURI + \n + Timestamp + \n + Body
 * 算法：HMAC-SHA256(secretKey, signString)，输出 Hex 小写。
 */
public final class ApiSignUtil2 {

    private static final String PARAM1 = "keyword";
    private static final String PARAM2 = "minPrice";
    private static final String PARAM3 = "minPrice";
    private static final String PARAM4 = "category";
    private static final String SIGN_KEY = "d45efba24ce14fcaab07d42306f89fb8";

    /**
     * 生成签名和毫秒时间戳，返回包含签名的简单结果对象（或 Map）
     * 对应 Python 函数中的 handler(args) 逻辑
     */
    public static SignResult generate(Long unixTimestampMs) throws Exception {
        // 获取当前北京时间，格式化为 yyyyMMddHHmmss（精确到秒）
        ZonedDateTime nowBeijing = ZonedDateTime.now(ZoneId.of("Asia/Shanghai"));
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyyMMddHHmmss");
        String timeStr = nowBeijing.format(formatter);

        // 将北京时间字符串解析为带时区的时间，去掉毫秒部分，得到 13 位毫秒级时间戳
        ZonedDateTime dt = ZonedDateTime.parse(timeStr, formatter.withZone(ZoneId.of("Asia/Shanghai")));
        if(unixTimestampMs==null) {
             unixTimestampMs = dt.toInstant().toEpochMilli(); // 13 位毫秒时间戳
        }
        // 构造参数列表，全部转为字符串
        List<String> paramsList = new ArrayList<>();
        paramsList.add(PARAM1);
        paramsList.add(PARAM2);
        paramsList.add(PARAM3);
        paramsList.add(PARAM4);
        paramsList.add(String.valueOf(unixTimestampMs));

        // 排序：忽略大小写，按字符串小写比较
        paramsList.sort((a, b) -> a.toLowerCase(Locale.ROOT).compareTo(b.toLowerCase(Locale.ROOT)));

        // 拼接字符串 + sign_key
        StringBuilder rawBuilder = new StringBuilder();
        for (String s : paramsList) {
            rawBuilder.append(s);
        }
        rawBuilder.append(SIGN_KEY);
        String raw = rawBuilder.toString();

        // 计算 HMAC-SHA256 签名
        String sign = hmacSha256(SIGN_KEY, raw);

        // 日志记录（可根据实际框架替换）
        System.out.printf("time: %d, sign: %s%n", unixTimestampMs, sign);

        // 构建返回结果
        SignResult result = new SignResult();
        result.setTime(unixTimestampMs);
        result.setSign(sign);
        result.setAsk(""); // 可根据需要返回其它字段
        return result;
    }

    /**
     * HMAC-SHA256 加密后转为十六进制字符串
     */
    private static String hmacSha256(String key, String data) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        SecretKeySpec secretKeySpec = new SecretKeySpec(key.getBytes(StandardCharsets.UTF_8), "HmacSHA256");
        mac.init(secretKeySpec);
        byte[] bytes = mac.doFinal(data.getBytes(StandardCharsets.UTF_8));
        return bytesToHex(bytes);
    }

    /**
     * 字节数组转十六进制字符串
     */
    private static String bytesToHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        for (byte b : bytes) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }

    /**
     * 简单的返回结果对象（可替换为 Map 或自定义类）
     */
    public static class SignResult {
        private long time;
        private String sign;
        private String ask;

        public long getTime() { return time; }
        public void setTime(long time) { this.time = time; }
        public String getSign() { return sign; }
        public void setSign(String sign) { this.sign = sign; }
        public String getAsk() { return ask; }
        public void setAsk(String ask) { this.ask = ask; }
    }

    // 测试示例
    public static void main(String[] args) throws Exception {
        SignResult result = generate(null);
        System.out.println("ask: " + result.getAsk());
        System.out.println("time: " + result.getTime());
        System.out.println("sign: " + result.getSign());
    }
}
