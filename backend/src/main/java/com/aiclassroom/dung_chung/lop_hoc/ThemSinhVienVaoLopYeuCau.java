package com.aiclassroom.dung_chung.lop_hoc;

import lombok.*;

import java.util.List;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ThemSinhVienVaoLopYeuCau {

    private List<String> emails;

    private List<Long> sinhVienIds;

    private String ghiChu;
}

