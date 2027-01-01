<!-- source: d6cc6f77f60b -->
# การดำเนินการ {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

ล็อกม่านม้วนหนึ่งตัวหรือมากกว่า: ตัวควบคุมจะคงม่านไว้ หรือบังคับให้เปิดสุดหรือปิดสนิท ชั่วระยะหนึ่ง
หรือจนกว่าคุณจะยกเลิกการล็อก ลำดับความสำคัญของการล็อกเมื่อเทียบกับกฎอื่น และวิธีที่การล็อกสิ้นสุด อยู่ใน
[หลักการทำงาน](how-it-works.md#locks)

![การดำเนินการ set_lock ในเครื่องมือสำหรับนักพัฒนา](images/ha-action-set-lock.png)

select *ล็อก* ที่หน้าอุปกรณ์ของม่านม้วนแต่ละตัว (ดู [เอนทิตี](entities.md#each-shutter)) ตั้งโหมดเดียวกัน
โดยไม่มีระยะเวลา

| ช่อง | จำเป็น | ความหมาย |
|---|---|---|
| target | ใช่ | อุปกรณ์ม่านม้วนของการผสานรวมหนึ่งตัวหรือมากกว่า (อุปกรณ์ของม่านม้วน ไม่ใช่ตัวควบคุมหลัก) |
| `mode` | ใช่ | `none` ยกเลิกการล็อก `hold`: ตัวควบคุมไม่เคลื่อนม่านม้วน `force_open`: เปิดสุด (100 % แม้เกิน *ตำแหน่งสูงสุด*) `force_closed`: ปิดสนิท (0 % แม้ต่ำกว่า *ตำแหน่งต่ำสุด*) |
| `duration` | ไม่ | ระยะเวลาที่ล็อก หากไม่ระบุ การล็อกจะคงอยู่จนกว่าจะยกเลิก |

การล็อกใหม่บนม่านม้วนที่ล็อกอยู่จะแทนที่การล็อกเดิม อุปกรณ์ที่ไม่ใช่ม่านม้วนของการผสานรวมจะทำให้เกิด
ข้อผิดพลาด และจะไม่มีม่านม้วนตัวใดถูกล็อก select *ล็อก* ของม่านม้วนแต่ละตัวแสดงการล็อกและตั้งการล็อก
โดยไม่มีระยะเวลา (ดู [เอนทิตี](entities.md#each-shutter))

`duration` เป็นเวลา เช่น `"02:00:00"` (สองชั่วโมง) หรือ `"00:30:00"` (ครึ่งชั่วโมง) ตัวอย่าง: `hold` ที่ตั้งเป็น
`"01:00:00"` เมื่อเวลา 13:00 จะคง `cover.living_room` ไว้ที่เดิมจนถึง 14:00 จากนั้นจะเคลื่อนไปยังตำแหน่งที่กฎ
ต้องการในขณะนั้น ระยะเวลาการล็อกคงอยู่ข้ามการรีสตาร์ต

### คำเตือนลูกเห็บ: ปิดเป็นเวลาสองชั่วโมง {#hail-warning-close-for-two-hours}

```yaml
automation:
  - alias: "Shutters closed on a hail warning"
    triggers:
      - trigger: state
        entity_id: binary_sensor.hail_warning
        to: "on"
    actions:
      - action: smart_shutter_control.set_lock
        target:
          device_id:
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Living room shutter
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Bedroom shutter
        data:
          mode: force_closed
          duration: "02:00:00"
```

### ล้างหน้าต่าง: เปิดไว้จนกว่าจะเสร็จ {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Living room shutter
        data:
          mode: force_open

  windows_done:
    alias: "Washing windows done"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9
        data:
          mode: none
```

ใช้ตัวเลือกเป้าหมายในตัวแก้ไขระบบอัตโนมัติเพื่อเลือกอุปกรณ์ ซึ่งจะแสดงเฉพาะม่านม้วนของการผสานรวมนี้
รหัสอุปกรณ์ข้างต้นเป็นค่าสมมติ ม่านม้วนของ `cover.living_room` ยังล็อกได้ด้วย
`select.select_option` บนเอนทิตี *ล็อก* ของมัน โดยใช้ `force_open` และใช้ `none` เพื่อยกเลิก
