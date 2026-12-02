package com.aiclassroom.dung_chung.ai;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;

import java.time.Duration;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
@Slf4j
public class GeminiDichVu {

    private final WebClient.Builder webClientBuilder;
    private final ObjectMapper objectMapper = new ObjectMapper();

    @Value("${gemini.api-key:}")
    private String geminiApiKey;

    @Value("${gemini.model:gemini-1.5-flash}")
    private String geminiModel;

    private static final List<String> DANH_SACH_MODEL_DU_PHONG = List.of(
            "gemini-1.5-flash",
            "gemini-2.0-flash",
            "gemini-1.5-pro",
            "gemini-2.5-flash"
    );

    private String layApiKeyHieuLuc() {
        String envKey = System.getenv("GEMINI_API_KEY");
        if (envKey != null && !envKey.isBlank()) {
            return envKey.trim();
        }
        return geminiApiKey;
    }

    public String goiGemini(String promptHeThong, String promptNguoiDung) {
        String activeKey = layApiKeyHieuLuc();
        if (activeKey == null || activeKey.isBlank()) {
            log.warn("Chưa cấu hình GEMINI_API_KEY");
            return null;
        }

        String combinedPrompt = (promptHeThong != null && !promptHeThong.isBlank())
                ? (promptHeThong + "\n\n" + promptNguoiDung)
                : promptNguoiDung;

        // Thử model chính trước
        String ketQua = goiGeminiModel(geminiModel, combinedPrompt, activeKey);
        if (ketQua != null && !ketQua.isBlank()) {
            return ketQua;
        }

        // Thử các model dự phòng tiếp theo
        for (String modelPhu : DANH_SACH_MODEL_DU_PHONG) {
            if (!modelPhu.equalsIgnoreCase(geminiModel)) {
                log.info("Đang chuyển sang model dự phòng: {}", modelPhu);
                ketQua = goiGeminiModel(modelPhu, combinedPrompt, activeKey);
                if (ketQua != null && !ketQua.isBlank()) {
                    return ketQua;
                }
            }
        }

        return null;
    }

    private String goiGeminiModel(String modelName, String combinedPrompt, String apiKey) {
        String url = "https://generativelanguage.googleapis.com/v1beta/models/" 
                + modelName + ":generateContent?key=" + apiKey;

        Map<String, Object> requestBody = Map.of(
                "contents", List.of(
                        Map.of(
                                "parts", List.of(
                                        Map.of("text", combinedPrompt)
                                )
                        )
                ),
                "generationConfig", Map.of(
                        "temperature", 0.7,
                        "maxOutputTokens", 2048
                )
        );

        try {
            String rawJson = webClientBuilder.build()
                    .post()
                    .uri(url)
                    .contentType(MediaType.APPLICATION_JSON)
                    .bodyValue(requestBody)
                    .retrieve()
                    .bodyToMono(String.class)
                    .timeout(Duration.ofSeconds(12))
                    .block();

            if (rawJson != null) {
                JsonNode root = objectMapper.readTree(rawJson);
                JsonNode candidates = root.path("candidates");
                if (candidates.isArray() && candidates.size() > 0) {
                    JsonNode textNode = candidates.get(0).path("content").path("parts").get(0).path("text");
                    if (!textNode.isMissingNode()) {
                        return textNode.asText();
                    }
                }
            }
        } catch (Exception e) {
            log.warn("Gọi Gemini model {} không thành công: {}", modelName, e.getMessage());
        }
        return null;
    }
}
